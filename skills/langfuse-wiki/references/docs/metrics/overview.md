# Metrics

Langfuse metrics derive actionable insights from [observability](../observability/overview.md) and [evaluation](../evaluation/overview.md) traces.

Metrics can be sliced and diced via the [customizable dashboards](features/custom-dashboards.md) and the [metrics API](features/metrics-api.md). Set up [alerts](../observability/features/alerts.md) to get notified when a metric crosses a threshold.

For how to decide which metrics are worth tracking, and how to turn what you see into concrete fixes, read [Monitoring in the Langfuse Academy](https://langfuse.com/academy/monitoring) and its chapter on [error analysis](https://langfuse.com/academy/monitoring/error-analysis).

  ![Langfuse metrics dashboard showing trace volume, model costs, evaluation scores, observation trends, and model usage](../../assets/images/docs/llm-analytics.png)

## Features

- [Custom Dashboards](features/custom-dashboards.md)
- [Metrics API](features/metrics-api.md)
- [Export to PostHog](https://langfuse.com/integrations/analytics/posthog)
- [Export to Mixpanel](https://langfuse.com/integrations/analytics/mixpanel)

## Metrics & Dimensions

Metrics:

- **Quality** is measured through user feedback, model-based scoring, human-in-the-loop scored samples or custom scores via SDKs/API (see [scores](../evaluation/overview.md)). Quality is assessed over time as well as across prompt versions, LLMs and users.
- **Cost and Latency** are accurately measured and broken down by user, session, geography, feature, model and prompt version.
- **Volume** based on the ingested traces and tokens used.

Dimensions:

- Trace name: differentiate between different use cases, features, etc. by adding a `name` field to your traces.
- User: track usage and cost by user. Just add a `userId` to your traces ([docs](../observability/features/user-tracking.md)).
- Tags: filter different use cases, features, etc. by adding [tags](../observability/features/tags.md) to your traces.
- Release and version numbers: track how changes to the LLM application affected your metrics.

For an exact definition, please refer to the [metrics API docs](features/metrics-api.md).
