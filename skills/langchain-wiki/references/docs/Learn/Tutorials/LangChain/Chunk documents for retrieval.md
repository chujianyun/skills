# Chunk documents for retrieval

> Choose a chunking strategy for RAG in LangChain, including recursive and token-based splitting, structure-aware and semantic chunking, small-to-big retrieval, and chunk metadata.

Chunking splits your source documents into smaller pieces before you embed and index them. Chunk boundaries decide what a retriever can return: a chunk that mixes several topics dilutes its embedding, and a chunk that splits one idea across two pieces hides context from the model. Chunking is one of the largest factors in [RAG](../../../Advanced%20usage/Retrieval.md) quality, and one of the least obvious to tune.

This guide covers how to choose and tune a chunking strategy. For the mechanics of each splitter, see the [text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters.md). The examples assume `docs` is a list of loaded [Document](https://reference.langchain.com/python/langchain-core/documents/base/Document) objects, as produced in [RAG with Deep Agents](https://docs.langchain.com/oss/python/deepagents/rag.md).

> [!TIP]
>
> Chunking choices are empirical. Trace and score them with [LangSmith](https://smith.langchain.com?utm_source=docs\&utm_medium=cta\&utm_campaign=langsmith-signup\&utm_content=oss-langchain-chunking): the [RAG evaluation tutorial](https://docs.langchain.com/langsmith/evaluate-rag-tutorial.md) shows how to measure retrieval and answer quality on a dataset, so you can compare strategies instead of guessing.

## Balance chunk size and overlap

Chunk size trades precision against context, and there is no universal best value. It depends on your documents, your embedding model, and the questions you expect.

* **Small chunks** produce focused embeddings and precise matches, but a single chunk may lack the surrounding context the model needs to answer.
* **Large chunks** carry more context per chunk, but their embeddings blur together multiple topics, which makes them harder to match and spends more tokens per retrieved chunk.

Chunk overlap repeats a portion of text between adjacent chunks so that an idea split at a boundary still appears whole in at least one chunk. A common starting point is an overlap of 10% to 20% of the chunk size.

| If retrieval | Adjust |
| - | - |
| Returns fragments that lack context to answer | Increase chunk size or overlap |
| Returns long chunks padded with irrelevant text | Decrease chunk size |
| Cuts related ideas across two chunks | Increase overlap, or split on structure |

Treat these as starting points and confirm them by [evaluating your chunking](#evaluate-your-chunking).

## Start with recursive character splitting

Start with [RecursiveCharacterTextSplitter](https://reference.langchain.com/python/langchain-text-splitters/character/RecursiveCharacterTextSplitter). It splits on a descending list of separators (paragraphs, then sentences, then words), which keeps semantically related text together whenever it fits within the target size. This is the recommended default for generic text.

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # target chunk size (characters)
    chunk_overlap=200,  # overlap between adjacent chunks (characters)
)
chunks = splitter.split_documents(docs)
```

## Size chunks by tokens

Character count is a proxy for what actually matters: embedding models have a token limit and bill by the token. Sizing chunks by tokens keeps each chunk within the model's limit and makes cost predictable. Use a token-based splitter when a chunk must fit a specific model, or when you want to control token cost directly.

`RecursiveCharacterTextSplitter.from_tiktoken_encoder` keeps the recursive separator strategy and measures chunk size in tokens instead of characters:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",
    chunk_size=256,  # target chunk size (tokens)
    chunk_overlap=32,  # overlap (tokens)
)
chunks = splitter.split_documents(docs)
```

> [!NOTE]
>
> The `cl100k_base` encoding is the tokenizer used by several OpenAI models. Other providers tokenize differently, so token counts are approximate across models. Choose the encoding that matches your embedding model when exact limits matter. For more token-splitting options, see [Split by tokens](https://docs.langchain.com/oss/python/integrations/splitters/split_by_token).

## Split on document structure

When a document has structure, such as Markdown, HTML, or source code, split along that structure. Structural boundaries keep related content together, and they let you capture the structure itself as metadata.

Markdown files are organized by headers. [`MarkdownHeaderTextSplitter`](https://docs.langchain.com/oss/python/integrations/splitters/markdown_header_metadata_splitter) splits on the headers you specify and records each header in the chunk's metadata, which you can later use to [filter retrieval](https://docs.langchain.com/oss/python/integrations/vectorstores.md#metadata-filtering). Header splits are whole sections, so follow with a size-based splitter when a section can exceed your target chunk size:

```python
from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
]
markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on)
header_chunks = markdown_splitter.split_text(markdown_text)
# Each chunk's metadata includes the headers that contain it.

size_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = size_splitter.split_documents(header_chunks)
```

Split source code along its own boundaries (functions, classes, and blocks) with `from_language`:

```python
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=500,
    chunk_overlap=0,
)
chunks = splitter.create_documents([source_code])
```

For HTML and JSON splitters, see the [text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters.md).

## Chunk by meaning

Semantic chunking places boundaries where the topic shifts rather than at a fixed size. It compares the embeddings of adjacent sentences and starts a new chunk when their similarity drops, which produces more coherent chunks for prose that lacks clear structure. The tradeoff is cost: it embeds the document while splitting it.

`SemanticChunker` lives in the unmaintained [`langchain-experimental`](https://pypi.org/project/langchain-experimental/) package. Prefer recursive or structure-aware splitting for new work. Consider semantic chunking only when fixed-size splitting cuts across ideas and structure-aware splitting does not apply, and treat the result as experimental.

## Retrieve more context than you embed

Small chunks match precisely, but they can leave out the surrounding context a model needs to answer. The small-to-big pattern separates the two concerns: embed and index small chunks for accurate matching, then return the larger passage that contains the matched chunk to the model.

To implement it, store a reference to the parent passage in each small chunk's metadata. After retrieval, look up and return the parent passage instead of the matched chunk.

The `ParentDocumentRetriever` helper implements this pattern and lives in the [`langchain-classic`](https://pypi.org/project/langchain-classic/) package.

## Attach metadata to chunks

Metadata on each chunk enables filtering and citation at retrieval time. Carry the source, the section, and the chunk's position so you can scope searches and attribute answers.

Set `add_start_index=True` to record where each chunk begins in the source document. Metadata from the source `Document` carries through to its chunks, and you can add custom fields:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    add_start_index=True,  # record each chunk's start offset in metadata
)
chunks = splitter.split_documents(docs)
# chunks[0].metadata includes "start_index" plus any metadata from the source document.
```

Structure-aware splitters add their own metadata, such as the Markdown headers that contain each chunk. Use these fields to [filter retrieval](https://docs.langchain.com/oss/python/integrations/vectorstores.md#metadata-filtering).

## Choose a strategy

Match the strategy to your document type, then tune size and overlap by measuring.

| Document type | Strategy |
| - | - |
| Prose without clear structure | [Recursive character splitting](#start-with-recursive-character-splitting), or [semantic chunking](#chunk-by-meaning) |
| Markdown or HTML | [Split on document structure](#split-on-document-structure) and keep headers as metadata |
| Source code | [Language-aware splitting](#split-on-document-structure) |
| Matches that need surrounding context | [Retrieve more context than you embed](#retrieve-more-context-than-you-embed) |
| Strict model token limits or cost constraints | [Size chunks by tokens](#size-chunks-by-tokens) |

## Evaluate your chunking

No chunking strategy is correct in the abstract; the right one is the one that retrieves the right context for your queries. Vary chunk size, overlap, and strategy, re-index, then compare retrieval and answer quality on a fixed dataset. See [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial.md) to set up the dataset and evaluators.

## See also

* [Retrieval](../../../Advanced%20usage/Retrieval.md): concepts and RAG architectures
* [Improve retrieval quality](Improve%20retrieval%20quality.md): metadata filters, hybrid search, MMR, and reranking
* [RAG with Deep Agents](https://docs.langchain.com/oss/python/deepagents/rag.md): loading, indexing, and querying documents
* [Text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters.md): the full catalog of splitters
* [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial.md): measure retrieval and answer quality

***

[Connect these docs](https://docs.langchain.com/use-these-docs.md) to your agent of choice via MCP for real-time answers.

[Edit this page on GitHub](https://github.com/langchain-ai/docs/edit/main/src/oss/langchain/chunking.mdx) or [file an issue](https://github.com/langchain-ai/docs/issues/new/choose).
