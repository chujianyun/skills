# Langfuse CLI

The Langfuse CLI wraps the entire [Langfuse API](public-api.md) so you can interact with Langfuse directly from the terminal. It is built for AI coding agents and power users who prefer the command line.

For tools that cannot run commands or install packages, connect the [Langfuse MCP server](mcp-server.md) instead. Both provide access to Langfuse features beyond prompt management.

  ![Langfuse CLI](../../../assets/images/changelog/2026-02-17-langfuse-cli.jpg)

Read the full documentation in the dedicated [CLI GitHub Repo](https://github.com/langfuse/langfuse-cli).

Get started by running:

```bash
npx @langfuse/cli api <resource> <action>
```

Or just ask your coding agent to do it for you:

```markdown
please install @langfuse/cli
```

  **Note:** The package was previously published under `langfuse-cli`. That
  package is identical to this one and will be updated alongside it until we
  release a new major version. We recommend using `@langfuse/cli` from now on.

  **The official Langfuse CLI is the npm package `@langfuse/cli`.** The
  deprecated `langfuse-cli` on PyPI is a separate tool from a third party, and
  its repository is archived. It installs a command named `lf` with different
  commands, and Langfuse does not maintain it. Run
  `npx @langfuse/cli api <resource> <action>` instead of
  `pip install langfuse-cli`.

## Move from `langfuse-cli` to the new `@langfuse/cli` package

We will maintain the `langfuse-cli` until the next major version, but we recommend using `@langfuse/cli` from now on.

To migrate from `langfuse-cli`, replace the package name in your command:

```bash
npx @langfuse/cli api <resource> <action>
# or
bunx @langfuse/cli api <resource> <action>
```

or switch:

```bash
# npm
npm uninstall --global langfuse-cli
npm install --global @langfuse/cli

# Bun
bun remove --global langfuse-cli
bun add --global @langfuse/cli
```

After migrating, continue running the CLI with the same `langfuse` command.

<a id="authentication"></a>
## Authentication

The CLI authenticates with the same project API key pair you use for the Langfuse SDKs and public API. Create a key pair under **Project settings → API Keys** in the Langfuse UI, then expose the credentials as environment variables before running CLI commands:

```bash
export LANGFUSE_PUBLIC_KEY="<your-project-id>"
export LANGFUSE_SECRET_KEY="sk-lf-..."

# Region-specific host. Defaults to https://cloud.langfuse.com (EU).
# US:    https://us.cloud.langfuse.com
# Japan: https://jp.cloud.langfuse.com
# HIPAA: https://hipaa.cloud.langfuse.com
# Self-hosted: your own deployment URL.
export LANGFUSE_BASE_URL="https://cloud.langfuse.com"
```

The CLI picks these up automatically — there is no separate `login` step. Keys are scoped to a single project, so use a different pair per project you want to interact with.

## What it can do

The CLI can do anything the [Langfuse API](public-api.md) can do.

It is generated from the full OpenAPI spec, so every endpoint (observations, prompts, datasets, scores, experiments, metrics, and more) is available as a CLI command. Read traces and sessions through `observations list`, filtered by `--trace-id` or `--session-id`. See the full [API Reference](https://api.reference.langfuse.com) for details.

Failures exit with a machine-readable code, so agents can tell what went wrong without parsing stderr: usage (2), configuration (3), network (4), HTTP failure (5), and local errors (6).

## Why use it

- **Let your coding agent manage Langfuse for you.** Cursor, Claude Code, Windsurf, etc. can use the CLI to create datasets, pull traces, update prompts, and more without you leaving the editor.
- **Script your workflows.** Automate repetitive tasks like exporting traces, batch-scoring, or syncing prompts across environments in CI/CD or bash scripts.
- **Faster than the UI for quick lookups.** Grab the last 5 traces, check a prompt version, or list scores in seconds.

## Pairs with Agent Skills

The CLI is designed to work together with [Agent Skills](agent-skill.md). The skill teaches agents how to discover endpoints, follow common workflows, and access documentation, all through the CLI. See [Langfuse for Agents](https://langfuse.com/agents) for the full picture of how the skill, CLI, and MCP server fit together, or read [the blog post](https://langfuse.com/blog/2026-02-13-will-you-be-my-cli).
