# Prompt Composability

As you create more prompts, you will often find yourself using the same snippets of text or instructions in multiple prompts. To avoid duplication, you can compose prompts by referencing other prompts.

## Why Use Composed Prompts?

- Create modular **prompt components** that can be reused across multiple prompts
- **Maintain** common instructions, examples, or context in a single place
- **Update dependent prompts** automatically when base prompts change

## Get started

**Langfuse UI**

When creating the prompt via the Langfuse UI, you can use the `Add prompt reference` button to insert a prompt reference into your prompt.

_[Video: Reference another prompt](https://static.langfuse.com/docs-videos/prompt-composability.mp4): Prompts > qa-answer-with-context-chat > “New version”. Click “Add prompt reference”, choose the prompt guidelines, reference it by label production and click “Copy and close”. Paste the copied @@@langfusePrompt tag into the user message, save the version, and open “Resolved prompt” to see the guidelines inlined._

**SDKs/API**

You can reference other **text** prompts in your prompts the following format:

```bash
@@@langfusePrompt:name=PromptName|version=1@@@
```

You can also use a label instead of a specific version for dynamic resolution:

```bash
@@@langfusePrompt:name=PromptName|label=production@@@
```

Not exactly what you need? Consider these similar features:

- [Variables](variables.md) for inserting dynamic text into prompts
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
