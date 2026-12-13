# Langfuse docs MCP server

The Langfuse Docs MCP server exposes the Langfuse docs to AI agents.

Core use case: Use Cursor (or other AI Coding Agent) to automatically integrate Langfuse Tracing into your codebase, see [get started](observability/get-started.md) for detailed instructions and an example prompt.

This is the Langfuse docs MCP server, which needs no sign-in. The [Langfuse MCP server](api-and-data-platform/features/mcp-server.md) is a separate server for the evals, prompts and traces in your project.

<a id="agent-skill"></a>
## Pair with the Agent Skill

You'll get better results when your agent also has the [Langfuse Agent Skill](api-and-data-platform/features/agent-skill.md) installed, next to the MCP server.

Install it from [GitHub](https://github.com/langfuse/skills), get it bundled via the [Langfuse MCP server](api-and-data-platform/features/mcp-server.md#bundled-skills), or follow the [Agent Skill setup](api-and-data-platform/features/agent-skill.md#install).

## Install

**Claude Code**

Add Langfuse Docs MCP to Claude Code via the CLI:

```bash
claude mcp add \
  --transport http \
  langfuse-docs \
  https://langfuse.com/api/mcp \
  --scope user
```

<details>
<summary>Manual configuration</summary>

Alternatively, add the following to your settings file:

- **User scope**: `~/.claude/settings.json`
- **Project scope**: `your-repo/.claude/settings.json`
- **Local scope**: `your-repo/.claude/settings.local.json`

```json
{
  "mcpServers": {
    "langfuse-docs": {
      "transportType": "http",
      "url": "https://langfuse.com/api/mcp",
      "verifySsl": true
    }
  }
}
```

**One-liner JSON import**

```bash
claude mcp add-json langfuse-docs \
  '{"type":"http","url":"https://langfuse.com/api/mcp"}'
```

Once added, start a Claude Code session (`claude`) and type `/mcp` to confirm the connection.

</details>

**Codex**

Add Langfuse Docs MCP to Codex via the CLI:

```bash
codex mcp add langfuse-docs --url https://langfuse.com/api/mcp
```

<details>
<summary>Manual configuration</summary>

Alternatively, add the following to `~/.codex/config.toml`:

```toml
[mcp_servers.langfuse-docs]
url = "https://langfuse.com/api/mcp"
```

Start a new Codex session, then run `codex mcp list` to confirm the server is registered.

</details>

**Cursor**

Add Langfuse Docs MCP to Cursor via the one-click install:

  [Install MCP Server in Cursor](https://cursor.com/en/install-mcp?name=langfuse-docs&config=eyJ1cmwiOiJodHRwczovL2xhbmdmdXNlLmNvbS9hcGkvbWNwIn0%3D)

<details>
<summary>Manual configuration</summary>

Add the following to your `mcp.json`:

```json
{
  "mcpServers": {
    "langfuse-docs": {
      "url": "https://langfuse.com/api/mcp"
    }
  }
}
```

</details>

**Windsurf**

Add Langfuse Docs MCP to Windsurf via the following steps:

1. Open Command Palette (⌘+Shift+P)
2. Open "MCP Configuration Panel"
3. Select `Add custom server`
4. Add the following configuration:

   ```json
   {
     "mcpServers": {
       "langfuse-docs": {
         "command": "npx",
         "args": ["mcp-remote", "https://langfuse.com/api/mcp"]
       }
     }
   }
   ```

**Copilot (in VSCode)**

Add Langfuse Docs MCP to Copilot in VSCode via the one-click install:

  [Install MCP Server in VS Code](vscode:mcp/install?%7B%22name%22%3A%22langfuse-docs%22%2C%22url%22%3A%22https%3A%2F%2Flangfuse.com%2Fapi%2Fmcp%22%7D)

<details>
<summary>Manual configuration</summary>

Add Langfuse Docs MCP to Copilot in VSCode via the following steps:

1. Open Command Palette (⌘+Shift+P)
2. Open "MCP: Add Server..."
3. Select `HTTP`
4. Paste `https://langfuse.com/api/mcp`
5. Select name (e.g. `langfuse-docs`) and whether to save in user or workspace settings
6. You're all set! The MCP server is now available in Agent mode

</details>

**Other MCP Clients**

Langfuse uses the `streamableHttp` protocol to communicate with the MCP server. This is supported by most clients.

```json
{
  "mcpServers": {
    "langfuse-docs": {
      "url": "https://langfuse.com/api/mcp"
    }
  }
}
```

If you use a client that does not support `streamableHttp` (e.g. Windsurf), you can use the `mcp-remote` command as a local proxy.

```json
{
  "mcpServers": {
    "langfuse-docs": {
      "command": "npx",
      "args": ["mcp-remote", "https://langfuse.com/api/mcp"]
    }
  }
}
```

## About

- Endpoint: `https://langfuse.com/api/mcp`
- Transport: `streamableHttp`
- Authentication: None

The [MCP Reference](https://mcp.reference.langfuse.com) is the canonical source for current Docs MCP tools, input schemas, and generated request examples.

## References

- Implementation of the MCP server: [route.ts](https://github.com/langfuse/langfuse-docs/blob/main/app/api/mcp/route.ts)
- [MCP Reference](https://mcp.reference.langfuse.com): reference for MCP servers, setup snippets, tools, schemas, and requests
- [Langfuse Agent Skill](api-and-data-platform/features/agent-skill.md): playbook that teaches coding agents how to use the Docs MCP server
- [Agentic Onboarding](observability/get-started.md) powered by the MCP server
- [Ask AI](ask-ai.md): RAG chat with the Langfuse docs to get answers to your questions
- [langfuse.com/llms.txt](https://langfuse.com/llms.txt): concise index with agent setup, when to use Langfuse, and links to per-section indexes ([llms-docs.txt](https://langfuse.com/llms-docs.txt), [llms-integrations.txt](https://langfuse.com/llms-integrations.txt), [llms-self-hosting.txt](https://langfuse.com/llms-self-hosting.txt))

<a id="rest-endpoint"></a>
## REST Endpoint

The underlying docs search (`searchLangfuseDocs` tool) is also available independently as a REST API at `https://langfuse.com/api/search-docs`.

```bash
curl "https://langfuse.com/api/search-docs?query=Langfuse+Docs+MCP+Server"
```

Use this endpoint directly when you need lightweight semantic search outside of MCP.

<a id="submit-feedback"></a>
## Submit feedback

Use `submitFeedback` to send user-approved feedback when you are not connected to a Langfuse project. Prefer the authenticated [submit feedback](api-and-data-platform/features/mcp-server.md#feedback) path when a project is available.

<a id="webmcp"></a>
## WebMCP

langfuse.com also registers the read-only docs tools (`searchLangfuseDocs`, `getLangfuseDocsPage`, `getLangfuseOverview`) with [WebMCP](https://github.com/webmachinelearning/webmcp). Browser agents can call them on any page of the site without connecting to the MCP endpoint. [`submitFeedback`](#submit-feedback) is not registered with WebMCP.

WebMCP is an early web standard. Only browsers and agents that implement it see the tools; see the [implementation status](https://github.com/webmachinelearning/webmcp/blob/main/implementation-status.md).
