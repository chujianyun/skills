# AI Gateway

Figure: AI Gateway overview.

1. Coding agents such as Claude Code, Codex and OpenCode, and your own apps, send requests to the AI Gateway, which runs in Langfuse.
2. The AI Gateway authorizes the gateway key and maps the model to a provider request.
3. The AI Gateway calls the model provider (Anthropic, OpenAI, Google AI, Bedrock and more) and returns the response.
4. On the Langfuse Platform, you apply Evals, Topics, Alerts and more on your traces.

AI is being used in many different areas of a company, with engineers using coding agents, often dozens of AI apps running in production, internally or externally. Companies need to keep visibility and control over rising AI usage, answering questions like:

- Who in our organization uses which models?
- What do we use it for?
- What does it cost?
- Is it secure?
- How can we optimize it?

The **Langfuse AI Gateway** is a central entry point to govern all AI traffic, easy to host, adopt, and enforce. It can log all requests natively in Langfuse to analyze and make decisions based on AI usage.

If you have feedback, questions, or feature requests, please [share them on GitHub](https://github.com/orgs/langfuse/discussions/19686).

  ![Gateway analytics page showing total cost, requests, tokens, cost over time, and cost and requests per user](../../assets/images/docs/ai-gateway/analytics.png)

## What the Langfuse AI Gateway can do

Most gateways tell you what AI costs. Because every call through the **Langfuse AI Gateway** becomes a full Langfuse trace, it's more powerful than that.

- **See and cap your spend.** Track cost and usage in the [AI spend dashboard](features/analytics.md) and set [budgets](features/budgets.md) per key, user, [group](features/budgets.md#group-budgets), or organization.
- **Control model usage.** [Approve models](features/models-and-providers.md) centrally, so expensive or unvetted ones don't creep in unnoticed, and [cap reasoning effort or disallow fast mode](features/models-and-providers.md#request-options) per policy.
- **Enforce guardrails.** Block, redact, or log PII, secrets, prompt injection, and custom patterns on requests and responses with [guardrails](features/guardrails.md).
- **Observe usage.** Log every call as a [complete trace](features/tracing.md) you can extend with [OpenTelemetry](https://langfuse.com/integrations/native/opentelemetry), use Langfuse as memory for agents via [MCP](../api-and-data-platform/features/mcp-server.md) and the [CLI](../api-and-data-platform/features/cli.md), and [export metrics and raw logs](../api-and-data-platform/features/export-to-blob-storage.md) to a data lake.

<a id="sidebar-folder-docs-gateway-features"></a>
## Features

Browse the [Features section](#sidebar-folder-docs-gateway-features) in the sidebar for a complete list of AI Gateway features.

<a id="roadmap"></a>
## Roadmap

This is only the beginning. We have a strong roadmap for the AI Gateway to help govern AI usage:

- **More providers:** custom providers that support the gateway's API formats
- **Model routing:** automatically pick the best model for the task

If you are interested in being a design partner on one of these, [reach out to us](https://langfuse.com/talk-to-us).

<a id="getting-started"></a>
## Getting Started

Depending on your role, you're likely looking to:

- [set up the gateway for your organization](get-started/set-up-gateway-as-an-admin.md) (admin)
- [start using your organization's gateway to send your LLM calls](get-started/send-your-first-request.md) (user)

For more information on how the gateway, keys, and model routing fit together, read [Core Concepts](concepts.md).
