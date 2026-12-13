# API & Data Platform

**Langfuse is designed to be open, extensible and flexible** (see [_why Langfuse?_](https://langfuse.com/why)). People using Langfuse are building all kinds of workflows and customizations on top of it. This is powered by our open data platform.

Example use cases:

- Billing based on LLM costs tracked in Langfuse
- Reporting of evaluation scores in external dashboards
- Fine-tuning based on raw exports of traces
- Correlation of LLM Evals with observed user behavior in Data Warehouse

## Start here

```mermaid
graph LR
    LF["Langfuse<br/><br/>• Traces<br/>• Prompts<br/>• Scores<br/>•Experiments<br/>•Evaluators"]

    LF --> API["Public API"]
    LF --> Dash["In-app Dashboards"]
    LF --> Metrics["Metrics API v2"]
    LF --> Observations["Observations API v2"]
    LF --> Export["Exports to S3 / DWH"]
```

Choose the data access path based on what you want to build:

| Goal                                                                                               | Recommended path                                                                                                                                       |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Work with Langfuse from a terminal or coding agent                                                 | [CLI](features/cli.md)                                                                                                        |
| Connect an AI tool that cannot run shell commands                                                  | [MCP Server](features/mcp-server.md)                                                                                          |
| Explore project data and take actions in the Langfuse UI                                           | [Halo](features/halo.md)                                                                                                      |
| Query aggregate cost, usage, latency, volume, or score metrics                                     | [Metrics API v2](../metrics/features/metrics-api.md#v2)                                                                                                |
| Retrieve experiment runs, items, and evaluation scores                                             | [Experiments API](features/public-api.md#experiments)                                                                         |
| Retrieve row-level [observations](../observability/concepts.md#observations-traces-and-sessions) | [Observations API v2](features/public-api.md#v2)                                                                              |
| Use the API from Python or JS/TS                                                                   | [Query via SDKs](features/query-via-sdks.md)                                                                                   |
| Export large volumes on a schedule                                                                 | [Blob Storage Export](features/export-to-blob-storage.md)                                                                     |
| Download a filtered one-off export                                                                 | [Export from UI](features/export-from-ui.md)                                                                                  |
| Manage prompts, datasets, projects, and other resources                                            | [Public API](features/public-api.md)                                                                                          |
| Generate a client or inspect the schema from the machine-readable spec                             | [OpenAPI spec](https://cloud.langfuse.com/generated/api/openapi.yml) (self-hosted v4.36.0+: `/api/openapi.yaml`, interactive reference at `/api/docs`) |

## Features

- [Langfuse for Agents](https://langfuse.com/agents)
- [CLI](features/cli.md)
- [MCP Server](features/mcp-server.md)
- [Halo](features/halo.md)
- [Public API](features/public-api.md)
- [Query via SDKs](features/query-via-sdks.md)
- [Observations API](features/public-api.md#v2)
- [Experiments API](features/public-api.md#experiments)
- [Metrics API](../metrics/features/metrics-api.md)
- [Export from UI](features/export-from-ui.md)
- [Export to Blob Storage](features/export-to-blob-storage.md)
- [Export to PostHog](https://langfuse.com/integrations/analytics/posthog)
- [Export to Mixpanel](https://langfuse.com/integrations/analytics/mixpanel)
