# Langfuse MCP server

The Langfuse [MCP](https://modelcontextprotocol.io) server lets AI agents set up and run evals, manage prompts and read traces in a Langfuse project. It covers evaluators and evaluation rules, scores, datasets and experiments, annotation queues, prompts, observations and metrics, and nearly half of its tools are for evaluation.

If you have feedback or ideas for new tools, please [share them on GitHub](https://github.com/orgs/langfuse/discussions/10605).

If your agent can install CLI tools and run bash commands, we recommend using the [Langfuse Agent Skill](agent-skill.md) with the [Langfuse CLI](cli.md). For [dashboard creation and maintenance](#dashboards), prefer MCP: it supports multi-query formulas, Markdown widgets, and the current widget schema through `getDashboardWidgetGuide`. This server also [bundles the Langfuse skills](#bundled-skills) for clients that support MCP skills.

This is the Langfuse MCP server, which needs a Langfuse API key. The [Langfuse docs MCP server](../../langfuse-docs-mcp-server.md) is a separate public server for searching the documentation.

## MCP Reference

The [MCP Reference](https://mcp.reference.langfuse.com) is the canonical source for current Langfuse MCP servers, setup snippets, tools, input schemas, and generated request examples.

**Both read and write tools are available by default.** If you only want to use read-only tools, configure your MCP client with an allowlist to restrict access to write operations. For a full list of tools, see the [MCP Reference](https://mcp.reference.langfuse.com).

<a id="set-up"></a>
## Set up

The Langfuse MCP server uses a stateless architecture. Use the following configuration to connect to the MCP server:

**Cloud EU**

- Endpoint: `https://cloud.langfuse.com/api/public/mcp`
- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header

**Cloud US**

- Endpoint: `https://us.cloud.langfuse.com/api/public/mcp`
- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header

**Cloud Japan**

- Endpoint: `https://jp.cloud.langfuse.com/api/public/mcp`
- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header

**HIPAA US**

- Endpoint: `https://hipaa.cloud.langfuse.com/api/public/mcp`
- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header

**Self-Hosted**

- Endpoint: `https://your-domain.com/api/public/mcp`
- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header
- For reverse-proxy deployments, and when [Halo](https://langfuse.com/self-hosting/configuration/halo#langfuse-mcp)'s
  worker calls MCP via an internal Docker or Kubernetes hostname, make sure the
  public `Host` header is preserved, or set `LANGFUSE_MCP_ALLOWED_HOSTS` to a
  comma-separated list of exact additional hostnames or origins accepted by the
  MCP endpoint. Otherwise, you get a `403` error.

### Get Authentication Header

Create or copy the secret key (`sk-lf-...`) of a project API key, or of an organization API key to work across all projects of the organization.

### Client Setup

**Claude Code**

1. Register the Langfuse MCP server with a single command, replace `{your-secret-key}` with your secret key:

   ```bash filename="terminal" /{your-secret-key}/
   # Langfuse Cloud (EU)
   claude mcp add --transport http langfuse https://cloud.langfuse.com/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"

   # Langfuse Cloud (US)
   claude mcp add --transport http langfuse https://us.cloud.langfuse.com/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"

   # Langfuse Cloud (Japan)
   claude mcp add --transport http langfuse https://jp.cloud.langfuse.com/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"

   # Langfuse Cloud (HIPAA)
   claude mcp add --transport http langfuse https://hipaa.cloud.langfuse.com/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"

   # Self-Hosted (HTTPS required)
   claude mcp add --transport http langfuse https://your-domain.com/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"

   # Local Development
   claude mcp add --transport http langfuse http://localhost:3000/api/public/mcp \
       --header "Authorization: Bearer {your-secret-key}"
   ```

2. Verify the connection by asking Claude Code to `list all prompts in the project`. Claude Code should use the `listPrompts` tool to return the list of prompts.

**Codex**

1. Add the Langfuse MCP server to `~/.codex/config.toml`, replace `{your-secret-key}` with your secret key:

**Cloud EU**

```toml filename="~/.codex/config.toml" /{your-secret-key}/
[mcp_servers.langfuse]
url = "https://cloud.langfuse.com/api/public/mcp"
http_headers = { "Authorization" = "Bearer {your-secret-key}" }
```

**Cloud US**

```toml filename="~/.codex/config.toml" /{your-secret-key}/
[mcp_servers.langfuse]
url = "https://us.cloud.langfuse.com/api/public/mcp"
http_headers = { "Authorization" = "Bearer {your-secret-key}" }
```

**Cloud Japan**

```toml filename="~/.codex/config.toml" /{your-secret-key}/
[mcp_servers.langfuse]
url = "https://jp.cloud.langfuse.com/api/public/mcp"
http_headers = { "Authorization" = "Bearer {your-secret-key}" }
```

**HIPAA US**

```toml filename="~/.codex/config.toml" /{your-secret-key}/
[mcp_servers.langfuse]
url = "https://hipaa.cloud.langfuse.com/api/public/mcp"
http_headers = { "Authorization" = "Bearer {your-secret-key}" }
```

**Self-Hosted**

```toml filename="~/.codex/config.toml" /{your-secret-key}/
[mcp_servers.langfuse]
url = "https://your-domain.com/api/public/mcp"
http_headers = { "Authorization" = "Bearer {your-secret-key}" }
```

2. Restart Codex and run `codex mcp list` to confirm the server is registered.
3. Verify the connection by asking Codex to `list all prompts in the project`. Codex should use the `listPrompts` tool to return the list of prompts.

**Cursor**

1. Open Cursor Settings (`Cmd/Ctrl + Shift + J`)
2. Navigate to **Tools & Integrations** tab
3. Click **"Add Custom MCP"**
4. Add your Langfuse MCP server configuration, replace `{your-secret-key}` with your secret key:

**Cloud EU**

```json filename="mcp.json" /{your-secret-key}/
{
  "mcp": {
    "servers": {
      "langfuse": {
        "url": "https://cloud.langfuse.com/api/public/mcp",
        "headers": {
          "Authorization": "Bearer {your-secret-key}"
        }
      }
    }
  }
}
```

**Cloud US**

```json filename="mcp.json" /{your-secret-key}/
{
  "mcp": {
    "servers": {
      "langfuse": {
        "url": "https://us.cloud.langfuse.com/api/public/mcp",
        "headers": {
          "Authorization": "Bearer {your-secret-key}"
        }
      }
    }
  }
}
```

**Cloud Japan**

```json filename="mcp.json" /{your-secret-key}/
{
  "mcp": {
    "servers": {
      "langfuse": {
        "url": "https://jp.cloud.langfuse.com/api/public/mcp",
        "headers": {
          "Authorization": "Bearer {your-secret-key}"
        }
      }
    }
  }
}
```

**HIPAA US**

```json filename="mcp.json" /{your-secret-key}/
{
  "mcp": {
    "servers": {
      "langfuse": {
        "url": "https://hipaa.cloud.langfuse.com/api/public/mcp",
        "headers": {
          "Authorization": "Bearer {your-secret-key}"
        }
      }
    }
  }
}
```

**Self-Hosted**

```json filename="mcp.json" /{your-secret-key}/
{
  "mcp": {
    "servers": {
      "langfuse": {
        "url": "https://your-domain.com/api/public/mcp",
        "headers": {
          "Authorization": "Bearer {your-secret-key}"
        }
      }
    }
  }
}
```

5. Save the file and restart Cursor
6. The server should appear in the MCP settings with a green dot indicating it's active

**Pi Agent**

[Pi](https://pi.dev) does not ship with built-in MCP support. Use the community-maintained [`pi-mcp-adapter`](https://github.com/nicobailon/pi-mcp-adapter) extension, which exposes MCP servers to Pi through a single proxy tool.

1. Install the extension and restart Pi:

   ```bash
   pi install npm:pi-mcp-adapter
   ```

2. Add the Langfuse MCP server to `~/.pi/agent/mcp.json`, replace `{your-secret-key}` with your secret key:

**Cloud EU**

```json filename="~/.pi/agent/mcp.json" /{your-secret-key}/
{
  "mcpServers": {
    "langfuse": {
      "url": "https://cloud.langfuse.com/api/public/mcp",
      "headers": {
        "Authorization": "Bearer {your-secret-key}"
      }
    }
  }
}
```

**Cloud US**

```json filename="~/.pi/agent/mcp.json" /{your-secret-key}/
{
  "mcpServers": {
    "langfuse": {
      "url": "https://us.cloud.langfuse.com/api/public/mcp",
      "headers": {
        "Authorization": "Bearer {your-secret-key}"
      }
    }
  }
}
```

**Cloud Japan**

```json filename="~/.pi/agent/mcp.json" /{your-secret-key}/
{
  "mcpServers": {
    "langfuse": {
      "url": "https://jp.cloud.langfuse.com/api/public/mcp",
      "headers": {
        "Authorization": "Bearer {your-secret-key}"
      }
    }
  }
}
```

**HIPAA US**

```json filename="~/.pi/agent/mcp.json" /{your-secret-key}/
{
  "mcpServers": {
    "langfuse": {
      "url": "https://hipaa.cloud.langfuse.com/api/public/mcp",
      "headers": {
        "Authorization": "Bearer {your-secret-key}"
      }
    }
  }
}
```

**Self-Hosted**

```json filename="~/.pi/agent/mcp.json" /{your-secret-key}/
{
  "mcpServers": {
    "langfuse": {
      "url": "https://your-domain.com/api/public/mcp",
      "headers": {
        "Authorization": "Bearer {your-secret-key}"
      }
    }
  }
}
```

3. Restart Pi and verify the connection by asking Pi to `list all prompts in the project`. Pi should use the `listPrompts` tool via the MCP proxy to return the list of prompts.

**Other MCP Clients**

- Transport: `streamableHttp`
- Authentication: Bearer token via authorization header
  - `Authorization: Bearer {your-secret-key}`

<a id="bundled-skills"></a>
## Bundled skills

The MCP server bundles the official [Langfuse Agent Skill](agent-skill.md) (`langfuse`) and migration skill (`migrate-to-langfuse`) via the [MCP Skills extension](https://modelcontextprotocol.io/extensions/skills/overview) (`io.modelcontextprotocol/skills`). Clients that support MCP skills, such as Claude Code 2.1.331 or later, discover and load them automatically once connected, and self-hosted deployments serve the skills matching their Langfuse version. If your client does not support MCP skills, [install the skill from GitHub](agent-skill.md#install) instead.

<a id="dashboards"></a>
## Create and maintain dashboards

Use MCP to turn an investigation into a saved dashboard — with multi-query formulas like cost per trace or error rate and Markdown notes — or to keep an existing dashboard up to date when observation names, metadata, or tracing change. For fields that cannot be a breakdown, ask your agent to add and maintain one filtered series per value.

The agent should start with `getDashboardWidgetGuide`. It returns the current definition schema, executable examples, and limits, including how to compare a small set of populations [when a breakdown is unsupported](../../metrics/features/custom-dashboards.md#fields-without-a-breakdown). The authoring flow is:

1. Discover the project's fields and actual values, then validate queries over the intended date range.
2. Save each chart or Markdown widget with `saveDashboardWidget`, then place it with `addDashboardPlacement`.
3. Read back the dashboard and widgets to verify what was saved. For edits, fetch the current widget and pass its `revision` as `expectedRevision` with the complete definition.

All MCP widget writes use the current definition format. `renderWidget` can preview an unsaved definition or an existing widget; clients supporting [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) display the chart inline, while other clients receive a text result. Existing tabbed Home cards can be converted with `convertDashboardPlacement`; the guide explains the required selections and read path.

External MCP tools use the project key's permissions and your client's approval controls. [Halo](halo.md#approvals) adds approval inside Langfuse. See [Dashboard tools and APIs](../../metrics/features/custom-dashboards.md#manage-dashboards-via-api) for the distinction between MCP widget authoring and classic REST writes.

<a id="logical-root-observations"></a>
## Filter logical root observations

The observation tools distinguish logical roots from physical parentage:

- `listObservations` accepts the optional boolean `isRootObservation` filter. Set it to `true` to match observations without a physical parent or observations explicitly marked as application roots by the SDK.
- Physical-parent filtering remains separate. An application-root observation can match `isRootObservation: true` even when it has a physical parent.
- `isRootObservation` is included in the default observation fields returned by `listObservations`.
- `getObservationFilterValues` supports `isRootObservation` as a filter-value column, so you can discover and combine logical-root values with other observation filters.

For the complete tool schemas and request examples, see the [MCP Reference](https://mcp.reference.langfuse.com).

<a id="feedback"></a>
## Feedback

We'd love to hear about your experience with the Langfuse MCP server. Share your feedback, ideas, and use cases in our [GitHub Discussion](https://github.com/orgs/langfuse/discussions/10605).

The `submitFeedback` tool is also available as [`POST /api/public/feedback`](https://api.reference.langfuse.com/#tag/feedback/POST/api/public/feedback).

## Related Documentation

- [MCP Reference](https://mcp.reference.langfuse.com) - Reference for MCP servers, setup snippets, tools, schemas, and requests
- [Agentic Prompt Management](../../prompt-and-skill-management/more/agent-access.md) - Use agents to retrieve, create, migrate, and update prompts
- [Prompt Management Overview](../../prompt-and-skill-management/prompts/overview.md) - Learn about Langfuse prompt management
- [Public API](public-api.md) - REST API for programmatic access
- [Langfuse Agent Skill](agent-skill.md) - Use Langfuse features from your coding agent
- [Langfuse for Agents](https://langfuse.com/agents) - Overview of the skill, CLI, and MCP server for coding agents
