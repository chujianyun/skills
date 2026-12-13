# Variables in Prompts

Variables are placeholders for dynamic strings in your prompts. They allow you to create flexible prompt templates that can be customized at runtime without changing the prompt definition itself.

All prompts support variables using the `{{variable}}` syntax. When you fetch a prompt from Langfuse and compile it, you provide values for these variables that get inserted into the prompt template.

## Get started

## Create prompt with variables

**Langfuse UI**

When creating a prompt in the Langfuse UI, simply use double curly braces `{{variable_name}}` to define a variable anywhere in your prompt text.

  ![Langfuse Playground variables panel with example values for context and customer-question placeholders](../../../assets/images/docs/playground-variables.png)

Variables work in both **text prompts** and **chat prompts**. You can use them in any message content.

**Python SDK**

```python
from langfuse import get_client

langfuse = get_client()

# Text prompt with variables
langfuse.create_prompt(
    name="movie-critic",
    type="text",
    prompt="As a {{criticLevel}} movie critic, do you like {{movie}}?",
    labels=["production"],
)

# Chat prompt with variables
langfuse.create_prompt(
    name="movie-critic-chat",
    type="chat",
    prompt=[
        {
            "role": "system",
            "content": "You are a {{criticLevel}} movie critic."
        },
        {
            "role": "user",
            "content": "What do you think about {{movie}}?"
        }
    ],
    labels=["production"],
)
```

**JS/TS SDK**

```typescript
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();

// Text prompt with variables
await langfuse.prompt.create({
  name: "movie-critic",
  type: "text",
  prompt: "As a {{criticLevel}} movie critic, do you like {{movie}}?",
  labels: ["production"],
});

// Chat prompt with variables
await langfuse.prompt.create({
  name: "movie-critic-chat",
  type: "chat",
  prompt: [
    {
      role: "system",
      content: "You are a {{criticLevel}} movie critic.",
    },
    {
      role: "user",
      content: "What do you think about {{movie}}?",
    },
  ],
  labels: ["production"],
});
```

## Compile variables at runtime

In your application, use the `.compile()` method to replace variables with actual values. Pass the variables as keyword arguments (Python) or an object (JavaScript/TypeScript).

**Python SDK**

```python
from langfuse import get_client

langfuse = get_client()

# Get the prompt
prompt = langfuse.get_prompt("movie-critic")

# Compile with variable values
compiled_prompt = prompt.compile(
    criticLevel="expert",
    movie="Dune 2"
)

# -> compiled_prompt = "As an expert movie critic, do you like Dune 2?"

# Use with your LLM
response = openai.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": compiled_prompt}]
)
```

**JS/TS SDK**

```typescript
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();

// Get the prompt
const prompt = await langfuse.prompt.get("movie-critic", {
  type: "text",
});

// Compile with variable values
const compiledPrompt = prompt.compile({
  criticLevel: "expert",
  movie: "Dune 2",
});

// -> compiledPrompt = "As an expert movie critic, do you like Dune 2?"

// Use with your LLM
const response = await openai.chat.completions.create({
  model: "gpt-4",
  messages: [{ role: "user", content: compiledPrompt }],
});
```

**LangChain (Python)**

```python
from langfuse import get_client
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

langfuse = get_client()

# For text prompts
langfuse_prompt = langfuse.get_prompt("movie-critic")
langchain_prompt = PromptTemplate.from_template(langfuse_prompt.get_langchain_prompt())

# Compile with variables
compiled = langchain_prompt.format(criticLevel="expert", movie="Dune 2")
# -> "As an expert movie critic, do you like Dune 2?"

# For chat prompts
langfuse_chat_prompt = langfuse.get_prompt("movie-critic-chat")
langchain_chat_prompt = ChatPromptTemplate.from_messages(
    langfuse_chat_prompt.get_langchain_prompt()
)

# Compile with variables
compiled_messages = langchain_chat_prompt.format_messages(
    criticLevel="expert",
    movie="Dune 2"
)
```

**LangChain (JS/TS)**

```typescript
import { LangfuseClient } from "@langfuse/client";
import { PromptTemplate, ChatPromptTemplate } from "@langchain/core/prompts";

const langfuse = new LangfuseClient();

// For text prompts
const langfusePrompt = await langfuse.prompt.get("movie-critic", {
  type: "text",
});
const langchainPrompt = PromptTemplate.fromTemplate(
  langfusePrompt.getLangchainPrompt()
);

// Compile with variables
const compiled = await langchainPrompt.format({
  criticLevel: "expert",
  movie: "Dune 2",
});
// -> "As an expert movie critic, do you like Dune 2?"

// For chat prompts
const langfuseChatPrompt = await langfuse.prompt.get("movie-critic-chat", {
  type: "chat",
});
const langchainChatPrompt = ChatPromptTemplate.fromMessages(
  langfuseChatPrompt.getLangchainPrompt()
);

// Compile with variables
const compiledMessages = await langchainChatPrompt.formatMessages({
  criticLevel: "expert",
  movie: "Dune 2",
});
```

Not exactly what you need? Consider these similar features:

- [Prompt references](composability.md) for reusing sub-prompts
- [Message placeholders](message-placeholders.md) for inserting arrays of complete messages instead of strings

Or related FAQ pages:

- [Can I dynamically select sub-prompts at runtime?](https://langfuse.com/faq/all/conditional-prompt-embedding)
- [Can I manage agent skills with Langfuse Prompt Management?](https://langfuse.com/faq/all/managing-skills-with-prompt-management)
- [How can I manage my prompts with Langfuse?](https://langfuse.com/faq/all/prompt-management-langfuse)
- [How do I list prompts with a specific label?](https://langfuse.com/faq/all/list-prompts-by-label)
- [How to configure retries and timeouts when fetching prompts?](https://langfuse.com/faq/all/error-handling-and-timeouts)
- [How to measure prompt performance?](https://langfuse.com/faq/all/how-to-measure-prompt-performance)
- [I'm not seeing the latest version of my prompt. Why?](https://langfuse.com/faq/all/old-prompt-version-caching)
- [Link prompt management with tracing in Langfuse](https://langfuse.com/faq/all/link-prompt-management-with-tracing)
- [Using external templating libraries (Jinja, Liquid, etc.) with Langfuse prompts](https://langfuse.com/faq/all/using-external-templating-libraries)
- [What happens when I fetch a prompt with a label that does not exist?](https://langfuse.com/faq/all/prompt-label-not-found)
- [What is prompt engineering?](https://langfuse.com/faq/all/what-is-prompt-engineering)
- [Which roles can edit prompts and change prompt labels?](https://langfuse.com/faq/all/who-can-edit-prompts-and-labels)

[Ask another question](../../ask-ai.md)
