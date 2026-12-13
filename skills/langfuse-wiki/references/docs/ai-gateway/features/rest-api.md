# REST API

You can call the gateway directly over HTTP, for example from a language without an SDK or from a script. Request and response bodies are the model provider's own, so for parameters and fields, see the provider's API reference linked in the [endpoints](#routes) table. This page covers what's specific to the gateway: base URLs, authentication, and endpoints.

<a id="base-urls"></a>
## Base URLs

| Route     | Base URL                                          |
| --------- | ------------------------------------------------- |
| OpenAI    | `https://gateway.cloud.langfuse.com/openai/v1`    |
| Anthropic | `https://gateway.cloud.langfuse.com/anthropic/v1` |

These are the EU URLs. For other regions, replace the host with your [gateway host](#gateway-hosts).

<a id="gateway-hosts"></a>
### Gateway hosts

| Region | Gateway host                               |
| ------ | ------------------------------------------ |
| EU     | `https://gateway.cloud.langfuse.com`       |
| US     | `https://gateway.us.cloud.langfuse.com`    |
| JP     | `https://gateway.jp.cloud.langfuse.com`    |
| HIPAA  | `https://gateway.hipaa.cloud.langfuse.com` |

A gateway key only works on its own region's host. On self-hosted Langfuse, use the gateway URL your deployment configured (`LANGFUSE_AI_GATEWAY_PUBLIC_URL`, see [Self-hosting the AI Gateway](https://langfuse.com/self-hosting/configuration/ai-gateway)).

<a id="authentication"></a>
## Authentication

Every endpoint requires a [gateway API key](authentication.md):

- **OpenAI route:** `Authorization: Bearer <gateway key>`
- **Anthropic route:** `x-api-key: <gateway key>`, or a Bearer token. If you send both, they must have the same value.

<a id="routes"></a>
## Endpoints

| Endpoint                                   | Provider reference                                                                                                             |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `GET /openai/v1/models`                    | [List models](https://developers.openai.com/api/reference/resources/models/methods/list)                                       |
| `GET /anthropic/v1/models`                 | [List models](https://platform.claude.com/docs/en/api/models/list)                                                             |
| `POST /openai/v1/responses`                | [Create a response](https://developers.openai.com/api/reference/resources/responses/methods/create)                            |
| `POST /openai/v1/responses/compact`        | [Compact a response](https://developers.openai.com/api/reference/resources/responses/methods/compact)                          |
| `POST /openai/v1/chat/completions`         | [Create a chat completion](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) |
| `POST /openai/v1/decisions`                | [Create a decision](https://developers.openai.com/api/reference/resources/decisions/methods/create)                            |
| `POST /openai/v1/embeddings`               | [Create embeddings](https://developers.openai.com/api/reference/resources/embeddings/methods/create)                           |
| `POST /anthropic/v1/messages`              | [Create a message](https://platform.claude.com/docs/en/api/messages/create)                                                    |
| `POST /anthropic/v1/messages/count_tokens` | [Count tokens](https://platform.claude.com/docs/en/api/messages/count_tokens)                                                  |

The models endpoints return the models your key can call, with IDs in the form `<connection>:<model>` (see [model IDs](models-and-providers.md#model-ids)) and `route:<slug>` for [virtual models](virtual-models.md). The gateway doesn't translate between formats, so each endpoint needs a connection to a provider that supports its API format.

  Other paths return `404`, including websockets and realtime APIs. Request
  bodies must be uncompressed: a `Content-Encoding` other than `identity` fails
  with `415`.

<a id="streaming-usage"></a>
## Streaming usage

On streamed Chat Completions requests, the gateway sets `stream_options.include_usage` so that every call gets token usage and cost.

  Your client receives a final chunk with an **empty `choices` array** and a
  `usage` object, just before `data: [DONE]`. Code that reads
  `chunk.choices[0]` on every chunk needs a guard.
