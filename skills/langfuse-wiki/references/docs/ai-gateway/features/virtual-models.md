# Virtual models

A virtual model exposes one model ID (`route:<slug>`) to load balance traffic by weight and fall back across models, connections, and providers. Organization owners and admins manage virtual models under **AI Gateway → Connections & Models → Virtual models**; other members with gateway access can view them under **Models** or via the `/models` [REST API](rest-api.md#routes).

  ![Edit virtual model dialog for route:coding-v2 showing a primary step with a 70/30 weighted split between two models and a fallback step](../../../assets/images/changelog/2026-12-08-ai-gateway-virtual-models.png)

<a id="create-a-virtual-model"></a>
## Create a virtual model

1. Go to **AI Gateway → Connections & Models → Virtual models** and select **Add virtual model**.
2. Enter a slug (lowercase letters, numbers, and hyphens, up to 64 characters). Clients pass `route:<slug>` as the model ID.
3. Configure up to **5** ordered routing steps. Each step holds **1 to 5** target models from any of your organization's connections and providers. When a step has multiple models, assign integer weights totaling `100%`.

All target models in a virtual model must support at least one common [API format](../concepts.md#routing). The gateway does not translate between formats.

An organization can have up to **200** virtual models. Creating, editing, and deleting virtual models are recorded in the [audit log](../../administration/audit-logs.md).

<a id="routing"></a>
## Load balancing and fallbacks

- **Weighted load balancing (within a step):** When a step has multiple targets, the gateway picks one by weight. Routing is pinned to the [session ID](tracing.md#request-headers), so the model does not switch within a session and prompt caching stays warm.
- **Ordered fallbacks (across steps):** Steps run in order. If a step's selected target fails with a retryable error, the gateway moves directly to the next step without retrying other targets in the same step.
- **Retryable failures:** HTTP `401`, `402`, `403`, `408`, `429`, `5xx`, and upstream transport or timeout errors before response headers arrive (while the request deadline remains and the client is still connected). Non-retryable responses such as `400`, `404`, and `422` are returned directly to the client.

  Disabled connections, targets whose connection does not support the request's
  API format, and connections whose credential exchange fails are skipped at
  routing time. If no eligible target remains, the request fails.

<a id="access-and-budgets"></a>
## Access policies, budgets, and pricing

Virtual models work with [model access policies](models-and-providers.md#model-access-policies) and [per-key model restrictions](models-and-providers.md#restrict-models-per-key) just like connection models.

- **Patterns:** Match virtual models with `route:<slug>`, `route:*`, or `*`, and exclude them with `-route:<slug>` or `-route:*`.
- **Request options:** Policy [request options](models-and-providers.md#request-options) (**Allow fast mode** and **Limit reasoning level**) apply to matching virtual models.
- **Pricing and budgets:** Requests are billed against [budgets](budgets.md) using the model that served the response. When a budget or **Only allow models with a price** policy applies, unpriced targets are skipped.

<a id="tracing"></a>
## Tracing

Every call through a virtual model records the target that handled it (`langfuse.gateway.connection.*` and the upstream model) alongside two routing metadata keys:

| Metadata key                       | Value                                                         |
| ---------------------------------- | ------------------------------------------------------------- |
| `langfuse.gateway.virtual_model`   | The virtual model ID (`route:<slug>`)                         |
| `langfuse.gateway.routing.attempt` | The 1-based attempt number (`1`, `2`, …) that handled the run |

When an earlier step fails before a fallback succeeds, each failed attempt is recorded as its own `ERROR` generation under the same trace ID (intermediate failed attempts omit full request input so large payloads aren't duplicated; the final generation carries full input). Response headers (`langfuse-provider`, `langfuse-provider-connection-id`, and `langfuse-observation-id`) reflect the target that served the response.
