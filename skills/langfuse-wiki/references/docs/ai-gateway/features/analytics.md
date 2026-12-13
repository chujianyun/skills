# Analytics

The **Analytics** page shows what your organization spends on the gateway and who uses it.

You can find it under **AI Gateway → Overview**. What you see depends on your role:

- **Owners and admins** see all gateway usage in the organization, including the **User** filter and cost and requests per user. Selecting users narrows the **Gateway key** filter to keys owned by those users (excluding service account keys).
- **People with the AI Gateway role** see only requests made with their own gateway keys.

  ![Gateway analytics page showing total cost, requests, tokens, cost over time, and cost and requests per user](../../../assets/images/docs/ai-gateway/analytics.png)

<a id="data-source"></a>
## Charts are only using gateway data

The charts read the generations the gateway records in its [ingestion project](../get-started/set-up-gateway-as-an-admin.md#configure-the-gateway), including [cancelled and interrupted requests](budgets.md#cancelled-requests). Only calls made with a gateway key are considered. SDK traces sent to the same project don't impact gateway analytics numbers.

  Analytics need recorded traces. `USAGE` [ingestion
  mode](tracing.md#ingestion-modes) is enough. On
  self-hosted Langfuse with ingestion mode `NONE`, the page shows "Gateway
  requests are not recorded" instead of charts. Cost is subject to the [known
  cost bugs](https://langfuse.com/faq/all/ai-gateway-known-limitations).

<a id="custom-dashboards"></a>
## Build your own dashboards

Gateway traces are regular Langfuse traces, so admins and owners can build their own [custom dashboards](../../metrics/features/custom-dashboards.md) in the ingestion project:

- To limit a chart to gateway traffic, filter on the metadata key `langfuse.gateway.api_key.id`.
- To chart a single team or cost center, add [key metadata](authentication.md#key-metadata) when you create keys and filter on `langfuse.gateway.api_key.metadata.<key>`.

<a id="alerts"></a>
## Alert on gateway spend

You can create [alerts](../../observability/features/alerts.md) in the [ingestion project](../get-started/set-up-gateway-as-an-admin.md#configure-the-gateway) on cost or request count. Filter by user, model, gateway key (`langfuse.gateway.api_key.id`), or [key metadata](authentication.md#key-metadata) such as a team or cost center.

  Alerts notify you when a threshold is crossed. They do not stop traffic. To
  block requests once spend reaches a budget, set [budgets](budgets.md).
