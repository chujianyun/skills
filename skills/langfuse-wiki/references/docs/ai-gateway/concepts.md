# Core concepts

This page explains how the gateway works: what happens to a request, which keys and settings are involved, and how a model call becomes a trace. To start using it, see [Set up the gateway](get-started/set-up-gateway-as-an-admin.md) for admins or [Send your first request](get-started/send-your-first-request.md) for developers.

<a id="architecture"></a>
## Components, architecture and request flow

The gateway serves as a layer between the user's AI requests and the model providers. Users authenticate with the AI gateway and pass on request content. The AI gateway routes the request to the correct model provider, executes the API call, and returns the result back to the user.

Figure: AI Gateway architecture.

1. A coding agent or AI application authenticates with a gateway key and sends the model name and URL along with the request body to the AI gateway, which runs in Langfuse.
2. The AI gateway authorizes the user with the gateway key and maps the model name and URL to a valid model provider request.
3. The AI gateway sends the API request to the external model provider (OpenAI, Anthropic) and returns the response to the client.
4. Langfuse tracing captures the request data, with different tracing options.

On Langfuse Cloud, Langfuse runs the gateway in the EU, US, JP, and HIPAA regions, each with its own [gateway host](features/rest-api.md#gateway-hosts). Gateway traces are stored in your organization's Langfuse region. Requests are forwarded to your model providers and processed under your agreement with them.

On self-hosted Langfuse, the gateway is a separate service that you deploy next to your instance. See [Self-hosting the AI Gateway](https://langfuse.com/self-hosting/configuration/ai-gateway).

<a id="credential-types"></a>
### Keys and connections

The gateway uses three types of keys. Clients hold user keys or service account keys, and only the gateway holds the provider API keys:

| Key type                                                                           | Origin                                          | Scope                                                                    | Provided by |
| ---------------------------------------------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------ | ----------- |
| [Provider API key](get-started/set-up-gateway-as-an-admin.md#add-provider-connections) | Model provider, for example OpenAI or Anthropic | Held only by the gateway. Clients never see it.                          | Owner/admin |
| [User key](features/authentication.md#key-types)                              | AI Gateway                                      | Scoped to one user. Stops working when the user leaves the organization. | User        |
| [Service account key](features/authentication.md#key-types)                   | AI Gateway                                      | Scoped to a CI or shared service. Not linked to an individual user.      | Owner/admin |

Because clients only hold gateway keys, you can rotate a provider key without changing any client, and revoke one person's access without affecting anyone else.

The gateway calls the provider with your own provider API keys, so the provider bills model usage to your provider account. Langfuse counts each recorded generation as a [billable unit](../administration/billable-units.md).

<a id="routing"></a>
### Model and key routing

An organization can add several provider connections, including more than one per provider.

**The URL path decides which API format the gateway expects.** Requests look exactly like requests to the provider. Only the base URL and the key change:

- `/openai/v1/responses` uses the OpenAI Responses API.
- `/openai/v1/chat/completions` uses the OpenAI Chat Completions API.
- `/openai/v1/decisions` uses the OpenAI Decisions API.
- `/openai/v1/embeddings` uses the OpenAI Embeddings API.
- `/anthropic/v1/messages` uses the Anthropic Messages API.

  The gateway doesn't convert one API format into the other, so a client that
  uses the OpenAI API can only call models from providers that support it, see
  [supported providers](features/models-and-providers.md#supported-providers).

**The model ID decides the connection.** Each model ID starts with the name of a connection, in the form `<connection>:<model>`. For example, `openai-prod:<model>` calls `<model>` with the connection named `openai-prod`. You can also call a [virtual model](features/virtual-models.md) (`route:<slug>`) to load balance across connections within a step and fall back to another step on retryable failures.

  Some coding agents send the provider's model names without a prefix, which
  also works for OpenAI and Anthropic models. See [model
  IDs](features/models-and-providers.md#model-ids).

  Organization owners and admins control which models each group, user, or API
  key can call with [model access
  policies](features/models-and-providers.md#model-access-policies).

<a id="tracing"></a>
## Tracing

You can enable tracing of the LLM calls in a couple of different tiers (see [Tracing](features/tracing.md) for more details):

| Mode                      | Recorded                                                                                                                                                                                                        |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `FULL`                    | Everything `USAGE` records, plus the full input (system prompt, tool definitions, messages, tool calls and results) and the streamed output (text, reasoning or thinking, and tool calls with parsed arguments) |
| `USAGE` (default)         | The model, token usage, cost, and latency, without input or output                                                                                                                                              |
| `NONE` (self-hosted only) | Nothing. The gateway only routes requests.                                                                                                                                                                      |

After the response, the gateway records the call as a generation in Langfuse asynchronously. See [how Langfuse captures data](../observability/concepts.md#how-langfuse-captures-data) for more.

<a id="tracing-context"></a>
### Tracing context around the LLM call

The gateway only sees model calls. It doesn't see what your app does around them, for example retrieval or tool execution. To trace those steps, instrument your app with the [Langfuse SDK](../observability/sdks/overview.md). To combine both, send the `traceparent` header of your current span with the request, and the gateway records its generation inside your trace. See [trace context and baggage](features/tracing.md#trace-context).
