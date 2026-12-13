# Concepts

This page discusses prompt and skill management concepts and best practices. If you haven't already, check out the [overview](overview.md) page to understand when to use prompts and skills.

Ready to start? Check out the guides to create your first [prompt](get-started/get-started-with-prompts.md) or [skill](get-started/get-started-with-skills.md).

<a id="prompts-and-skills-at-a-glance"></a>
## Prompts and skills at a glance

Prompts and skills **both provide instructions** to an AI application, but the application uses them differently.

|                          | Prompts                                                        | Skills                                                                                                                                      |
| ------------------------ | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **Use case**             | Short set of instructions you always want to pass to the agent | Instructions/supporting resources for a task or workflow, not needed in every agent run                                                     |
| **Structure**            | A single file                                                  | A `SKILL.md` file and optional supporting files and folders, following the open [Agent Skills format](https://agentskills.io/specification) |
| **Loading into context** | The entire prompt immediately                                  | Skill metadata at first, further file loading by progressive disclosure when the agent decides it needs them                                |

<a id="versioning-and-labels"></a>
## Versioning and Labels

Understanding how versions and labels work together is essential for managing prompts and skills in production. They serve different but complementary purposes.

<a id="versions"></a>
### Versions

Versions provide an immutable history of every change. An update creates a new version, such as `1`, `2`, and `3`.

A version is always scoped to the entire prompt or skill object. This means that if one file in a skill changes, the entire skill (all its files) gets a new version.

| Object | Version 1 | Change | Version 2 |
| --- | --- | --- | --- |
| Prompt | `prompt.txt` | Change to `prompt.txt` | `prompt.txt` (+4, −2) |
| Skill | `SKILL.md`, `references/reference-1.md`, `references/reference-2.md` | Change to `references/reference-1.md` | `SKILL.md`, `references/reference-1.md` (+18, −7), `references/reference-2.md` |

<a id="labels"></a>
### Labels

Labels are pointers to specific versions. Your code would typically point to labels. Common labels include:

- `production` - Default label, used by production applications
- `latest` - Always points to the newest version
- `Custom labels` - Create labels for staging, testing, tenants, or A/B tests

Learn more about versioning and labels for [prompts](features/prompt-version-control.md) and [skills](features/skill-version-control.md).

```mermaid
graph LR
    subgraph "Prompt or Skill"
      subgraph "Version History"
          V1["Version 1"]
          V2["Version 2"]
          V3["Version 3"]
          V4["Version 4"]
          V1 -.-> V2
          V2 -.-> V3
          V3 -.-> V4
      end

      subgraph "Labels"
        PROD["🏷️ production<br/>(default)"]
        LATEST["🏷️ latest<br/>(auto-updated)"]
        STAGING["🏷️ staging<br/>(custom)"]
      end
    end

    PROD -->|targets| V2
    LATEST -->|targets| V4
    STAGING -->|targets| V4

    CLIENT["Client Request<br/>label='production'"] -->|resolves via| PROD

    class V1,V2,V3,V4 version
    class PROD,LATEST,STAGING label
    class CLIENT client
```

<a id="deployment-workflow"></a>
### Deployment workflow

Here's a typical workflow for deploying prompt or skill changes:

1. **Create and test**: Create a new prompt or skill version (automatically gets the latest label)
2. **Validate**: Test the new version in your development environment or using the playground
3. **Deploy**: Update the production label to point to the new version
4. **Monitor**: Your production application automatically picks up the new version on the next fetch
5. **Rollback if needed**: Simply reassign the production label back to a previous version

Since your code references the labels, all this happens without changing code.

<a id="tags"></a>
### Tags

Tags such as `support` or `billing` group prompts or skills across their versions. Use them to filter prompt and skill lists. For skills, you can also use tags to install several skills with the CLI. Labels select a version of each prompt or skill.

<a id="prompt-concepts"></a>
## How prompts work

### The prompt object

Langfuse considers a prompt to be a combination of both the instructions for the LLM (this can be a single string or an array of messages) and, optionally, [additional configuration](features/config.md) that influences the behavior.

For detailed information about all prompt object fields and methods, see the [SDK reference documentation](https://langfuse-js-git-main-langfuse.vercel.app/interfaces/_langfuse_core.Prompt.Chat.html).

<a id="text-vs-chat-prompts"></a>
#### Chat vs. text prompts

Langfuse supports two prompt types. The `type` field determines the format and cannot be changed after creation.

**Text prompts** are single strings, ideal for simple use cases or when you only need a system message.

**Chat prompts** are arrays of messages with specific roles (system, user, assistant), useful when you want to manage complete conversation structures, include example exchanges, or handle chat history.

```json filename="Text prompt example"
{
  "name": "movie-critic",
  "type": "text",
  "prompt": "As a movie critic, do you like Dune 2?",
  "version": 1
}
```

```json filename="Chat prompt example"
{
  "name": "movie-critic-chat",
  "type": "chat",
  "prompt": [
    {
      "role": "system",
      "content": "You are a movie critic."
    },
    {
      "role": "user",
      "content": "Do you like Dune 2?"
    }
  ],
  "version": 1
}
```

**When to use chat prompts:** Most applications start with a text prompt. As you build more complex logic that requires managing multiple messages, role-based structures, or chat history, it makes sense to switch to chat prompts. This allows you to manage the complete conversation structure in your prompt management system.

<a id="dynamic-rendering-of-prompts"></a>
#### Dynamic rendering of prompts

You can add variables to your prompts that can be dynamically filled out at runtime. There are different types of variables you can use, explained below.

Prompts support three ways to insert dynamic content at runtime:

| Type                                                                          | Use Case                                                                  |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| [Variables](features/variables.md)                       | Insert dynamic text into messages                                         |
| [Prompt References](features/composability.md)           | Reuse prompts across other prompts, avoid duplicating common instructions |
| [Message Placeholders](features/message-placeholders.md) | Insert arrays of messages (e.g., chat history)                            |

<a id="prompt-caching"></a>
### Prompt caching

Langfuse Prompt Management uses cached prompts for 2 main reasons

1. it adds no latency to your application.
2. it removes availability risk.

This means your first few traces after updating a prompt might still be using the old version. If immediate updates are critical for your use case, you can disable caching or configure a shorter TTL (time-to-live).

See the [caching documentation](features/caching.md) for details on how caching works and how to configure it.

<a id="skill-concepts"></a>
## How skills work

<a id="skill-structure"></a>
### Skill structure

Every skill has a root `SKILL.md` and can include supporting files and folders.

<a id="frontmatter"></a>
### Frontmatter and instructions

`SKILL.md` starts with YAML frontmatter between `---` lines, followed by Markdown instructions:

```markdown filename="refund-policy/SKILL.md"
---
name: refund-policy
description: Review refund requests and explain eligibility. Use when a customer asks for a refund.
---

# Handle a refund request

1. Find the customer's order and purchase date.
2. Read [the eligibility rules](references/eligibility.md).
3. Explain the outcome and the next step to the customer.
```

The required `name` identifies the skill in your Langfuse project. The required `description` tells an agent what the skill does and when to use it. Langfuse preserves additional frontmatter; your agent framework determines how fields such as `allowed-tools` are interpreted.

<a id="progressive-loading"></a>
### Progressive loading

An agent can load skills in stages:

1. Read skill names and descriptions to find a relevant skill.
2. Read that skill's `SKILL.md` instructions.
3. Open reference files or run scripts as the task requires.

<a id="manifests-and-files"></a>
### Manifests and files

The API returns a **manifest** containing the skill's name, description, version, and file list. Each file has a path and a content hash. A path identifies a file within the skill; a hash identifies its contents. You can fetch only the files you need and reuse content you have already cached. See [API loading](get-started/get-started-with-skills.md#api-fetch).

Keep the selected version fixed during a run so the instructions and supporting files come from the same revision.
