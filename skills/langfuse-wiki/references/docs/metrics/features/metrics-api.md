# Metrics API

```
GET /api/public/v2/metrics
```

The **Metrics API** enables you to retrieve customized analytics from your Langfuse data.
This endpoint allows you to specify dimensions, metrics, filters, and time granularity to build powerful custom reports and dashboards for your LLM applications.

## What you can do

Use the Metrics API to:

- Aggregate cost, token usage, volume, latency, and score data.
- Group results by supported dimensions, such as model or trace attributes.
- Filter data and analyze trends over time.
- Power custom reports, dashboards, billing, and monitoring workflows.

For supported views, fields, query parameters, response schemas, and interactive examples, see the [v2 Metrics API Reference](https://api.reference.langfuse.com/#tag/metricsv2/GET/api/public/v2/metrics). For practical Python examples, see the [Metrics API v2 cookbook](https://langfuse.com/guides/cookbook/example_metrics_api_v2).

The deprecated `GET /api/public/metrics` and `GET /api/public/metrics/daily` endpoints are documented, with migration steps, in [Migration of deprecated APIs](https://langfuse.com/faq/all/deprecated-api-migration).

<a id="v2"></a>
## Metrics API v2

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4+ |

**Data availability:** Data from older SDKs (`langfuse-python` < `4.7.0`, `langfuse-js` < `5.4.0`) or direct OpenTelemetry exporters that do not send `x-langfuse-ingestion-version: 4` can be delayed by up to 15 minutes on v2 endpoints. Upgrade to [Python SDK v4.7.0+](../../observability/sdks/upgrade-path/python-v3-to-v4.md) or [JS/TS SDK v5.4.0+](../../observability/sdks/upgrade-path/js-ts-v4-to-v5.md), or [set that header on your OTEL span exporter](https://langfuse.com/integrations/native/opentelemetry#real-time-ingestion) to see new data in real time. Details: [Versions & Compatibility](../../versions-and-compatibility.md#faq-delay).

On self-hosted Langfuse v3, use the [Metrics API v1](https://langfuse.com/faq/all/deprecated-api-migration#metrics-v1) instead; see the [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server).

```
GET /api/public/v2/metrics
```

The v2 Metrics API provides significant performance improvements through an optimized data architecture built on the wide observations table, which minimizes database work per query.

### Key Changes from v1

**The `traces` view is no longer available in v2.** Instead, use the `observations` view which is both faster and more powerful compared to v1.

### Available Views in v2

| View                 | Description                                                                                   |
| -------------------- | --------------------------------------------------------------------------------------------- |
| `observations`       | Query observation-level data with optional trace-level aggregations                           |
| `scores-numeric`     | Query numeric scores                                                                          |
| `scores-categorical` | Query categorical (string) scores                                                             |
| `scores-boolean`     | Query boolean scores; group or filter by `booleanValue`, or average `value` for the true rate |
| `billable-units`     | Query [billable units](../../administration/billable-units.md#project-usage) by ingestion time   |

### Row Limit

The v2 Metrics API enforces a default `config.row_limit` of 100 rows per query to ensure consistent performance. You can specify a custom `config.row_limit` in your query to override this default, up to a maximum of 1,000 rows.

<a id="high-cardinality-dimensions"></a>
### High Cardinality Dimensions

Dimensions like `id`, `traceId`, `userId`, and `sessionId` are high cardinality. Grouping by these high cardinality fields is extremely expensive and rarely useful in practice. You can group by them only in top-N queries, which must:

- set `config.row_limit` explicitly,
- include an `orderBy` with direction `desc` on one of the query's metrics, and
- not set `timeDimension`.

See [Top users by cost](#example-top-users-by-cost) for an example. High cardinality dimensions are always available for filtering.

### Semantic-root filtering and grouping

The v2-only `isRootObservation` boolean dimension identifies application entry points. `true` includes both outer roots with no parent and app roots whose OpenTelemetry instrumentation or infrastructure parent was filtered from export by the SDK. Use it to count, filter, or group application entry points without missing the latter case. See [Logical root observations](../../api-and-data-platform/features/public-api.md#logical-root-observations) for the distinction between physical and logical roots and trace-counting edge cases.

For example, add this condition to a query's `filters` array to count semantic roots:

```json
[
  {
    "column": "isRootObservation",
    "operator": "=",
    "value": true,
    "type": "boolean"
  }
]
```

### Ordering by metrics

When ordering by an aggregated metric, use the returned metric field name in the format `{aggregation}_{measure}`, for example `sum_totalCost` for `{ "measure": "totalCost", "aggregation": "sum" }`. When ordering by the time dimension, use the returned field name `time_dimension`.

### Example: Most expensive models used in observations

```bash
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  -G \
  --data-urlencode 'query={
    "view": "observations",
    "metrics": [{"measure": "totalCost", "aggregation": "sum"}],
    "dimensions": [{"field": "providedModelName"}],
    "filters": [],
    "fromTimestamp": "2025-12-01T00:00:00Z",
    "toTimestamp": "2025-12-16T00:00:00Z",
    "orderBy": [{"field": "sum_totalCost", "direction": "desc"}],
    "config": {"row_limit": 1000}
  }' \
  https://cloud.langfuse.com/api/public/v2/metrics
```

<a id="example-top-users-by-cost"></a>
### Example: Top users by cost

The 10 users with the highest LLM cost in production. `userId` is a [high cardinality dimension](#high-cardinality-dimensions), so the query sets `config.row_limit` and orders by `sum_totalCost` descending.

```bash
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  -G \
  --data-urlencode 'query={
    "view": "observations",
    "metrics": [{"measure": "totalCost", "aggregation": "sum"}],
    "dimensions": [{"field": "userId"}],
    "filters": [{"column": "environment", "operator": "=", "value": "production", "type": "string"}],
    "fromTimestamp": "2025-12-01T00:00:00Z",
    "toTimestamp": "2025-12-08T00:00:00Z",
    "orderBy": [{"field": "sum_totalCost", "direction": "desc"}],
    "config": {"row_limit": 10}
  }' \
  https://cloud.langfuse.com/api/public/v2/metrics
```

```json
{
  "data": [
    { "userId": "user-17", "sum_totalCost": 0.777 },
    { "userId": "user-24", "sum_totalCost": 0.014 }
  ]
}
```
