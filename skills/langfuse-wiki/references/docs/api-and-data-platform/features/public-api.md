<a id="public-api"></a>
# Public API

Langfuse is open and meant to be extended via custom workflows and integrations. All Langfuse data and features are available via the API.

There are 3 different groups of APIs:

- This page -> Project-level APIs: CRUD traces/evals/prompts/configuration within a project
- [Organization-level APIs](../../administration/scim-and-org-api.md): provision projects, users (SCIM), and permissions
- [Instance Management API](https://langfuse.com/self-hosting/administration/instance-management-api): administer organizations on self-hosted installations

<a id="api-reference"></a>
## API reference

This page covers concepts and workflows. For the complete request and response contract of every endpoint — parameters, schemas, and interactive examples — see the API reference:

- API Reference: https://api.reference.langfuse.com
- OpenAPI spec: https://cloud.langfuse.com/generated/api/openapi.yml (includes the [organization-scoped endpoints](../../administration/scim-and-org-api.md); the self-hosted [Instance Management API](https://langfuse.com/self-hosting/administration/instance-management-api) has its own spec: https://cloud.langfuse.com/generated/organizations-api/openapi.yml)
- Self-hosted: every instance running Langfuse v4.36.0 or later serves its own spec at `/api/openapi.yaml` and an interactive reference at `/api/docs`

For dashboard automation, see [Dashboard tools and APIs](../../metrics/features/custom-dashboards.md#manage-dashboards-via-api). REST manages dashboards, placements, and classic single-query widgets; use the UI or [MCP](mcp-server.md#dashboards) to create or edit multi-query and Markdown widgets.

<a id="quickstart"></a>
## Quickstart

<a id="authentication"></a>
### Obtain credentials

Create a [project or organization API key](../../administration/access-control-rbac.md#api-keys). Send its secret key as a Bearer token and the project ID in the `langfuse-project-id` header.

<a id="base-urls"></a>
### Select the regional base URL

**Path**

```
/api/public
```

**Cloud US**

```
https://us.cloud.langfuse.com/api/public
```

**Cloud EU**

```
https://cloud.langfuse.com/api/public
```

**Cloud Japan**

```
https://jp.cloud.langfuse.com/api/public
```

**HIPAA US**

```
https://hipaa.cloud.langfuse.com/api/public
```

### Make an authenticated request

Example:

```bash
curl -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  https://cloud.langfuse.com/api/public/projects
```

### Understand the result

A successful response returns the project associated with your API key:

```json
{
  "data": [
    {
      "id": "clxxxx",
      "name": "My Project",
      "organization": {
        "id": "clyyyy",
        "name": "My Org"
      }
    }
  ]
}
```

Use the same credentials and regional base URL for the rest of the Public API.

<a id="access-via-sdks"></a>
## Access via SDKs

Both the Langfuse [Python SDK](../../observability/sdks/overview.md) and the [JS/TS SDK](../../observability/sdks/overview.md) provide a strongly-typed wrapper around our public REST API for your convenience. The API methods are accessible via the `api` property on the Langfuse client instance in both SDKs.

You can use your editor's Intellisense to explore the API methods and their parameters. See [Query via SDKs](query-via-sdks.md) for more examples.

From Python SDK v4 and JS/TS SDK v5 onward, the high-performance observations and
metrics resources are the defaults: `api.observations` and `api.metrics`.
Scores API v3 is available as `api.scores_v3` in Python SDK `4.8.1+` and
`api.scoresV3` in JS/TS SDK `5.5.0+`; the `api.scores` v2 reads are deprecated
([migration guide](https://langfuse.com/faq/all/deprecated-api-migration#scores)). Deprecated v1
resources moved under `api.legacy.*` (Python: `*_v1`, JS/TS: `*V1`). Python
SDK v5 and JS/TS SDK v6 have no `api.legacy` namespace: the legacy
observations and metrics read resources and `api.legacy.score_v1` /
`api.legacy.scoreV1` (including `create` and `delete`) are removed, as are the
`api.scores` v2 reads. In these versions, `api.scores` holds all score
endpoints: `api.scores.get_many` / `api.scores.getMany` reads Scores API v3,
next to `create` and `delete`, and `api.scores_v3` / `api.scoresV3` are
removed. Use `api.observations`, `api.metrics`, and `api.scores`
instead.

Observations API v2 and Metrics API v2 are available on Langfuse Cloud and
self-hosted Langfuse v4. On self-hosted Langfuse v3, use the `api.legacy.*`
resources. See [Versions & Compatibility](../../versions-and-compatibility.md#sdk-server).

When fetching [prompts](../../prompt-and-skill-management/get-started/get-started-with-prompts.md#use-prompt-diy), please use the `get_prompt` (Python) / `prompt.get` (JS/TS) methods on the Langfuse client to benefit from client-side caching, automatic retries, and fallbacks.

**Python SDK**

When using the [Python SDK](../../observability/sdks/overview.md):

```python
from langfuse import get_client

langfuse = get_client()

# Retrieve row-level observations via Observations API v2
observations = langfuse.api.observations.get_many(
    trace_id="trace-id",
    fields="core,basic,usage",
    limit=100,
)

# Retrieve aggregates via Metrics API v2
metrics = langfuse.api.metrics.metrics(query="""
{
  "view": "observations",
  "metrics": [{"measure": "totalCost", "aggregation": "sum"}],
  "dimensions": [{"field": "providedModelName"}],
  "filters": [],
  "fromTimestamp": "2025-05-01T00:00:00Z",
  "toTimestamp": "2025-05-13T00:00:00Z"
}
""")

# explore more endpoints via Intellisense
langfuse.api.*
await langfuse.async_api.*
```

**JS/TS SDK**

```ts
import { LangfuseClient } from '@langfuse/client';

const langfuse = new LangfuseClient();

// Retrieve row-level observations via Observations API v2
const observations = await langfuse.api.observations.getMany({
  traceId: "trace-id",
  fields: "core,basic,usage",
  limit: 100,
});

// Retrieve aggregates via Metrics API v2
const metrics = await langfuse.api.metrics.metrics({
  query: JSON.stringify({
    view: "observations",
    metrics: [{ measure: "totalCost", aggregation: "sum" }],
    dimensions: [{ field: "providedModelName" }],
    filters: [],
    fromTimestamp: "2025-05-01T00:00:00Z",
    toTimestamp: "2025-05-13T00:00:00Z"
  })
});

// explore more endpoints via Intellisense
langfuse.api.*
```

**Java SDK**

Install Langfuse by adding the following to your `pom.xml`:

```xml
<dependencies>
  <dependency>
    <groupId>com.langfuse</groupId>
    <artifactId>langfuse-java</artifactId>
    <version>0.0.1-SNAPSHOT</version>
  </dependency>
</dependencies>

<repositories>
  <repository>
    <id>github</id>
    <name>GitHub Package Registry</name>
    <url>https://maven.pkg.github.com/langfuse/langfuse-java</url>
  </repository>
</repositories>
```

Instantiate and use the Java SDK via:

```java
import com.langfuse.client.LangfuseClient;
import com.langfuse.client.resources.prompts.types.PromptMetaListResponse;
import com.langfuse.client.core.LangfuseClientApiException;

LangfuseClient client = LangfuseClient.builder()
  .url("https://cloud.langfuse.com") // 🇪🇺 EU data region
  // Other Langfuse data regions:
  // .url("https://us.cloud.langfuse.com") // 🇺🇸 US
  // .url("https://jp.cloud.langfuse.com") // 🇯🇵 Japan
  // .url("https://hipaa.cloud.langfuse.com") // ⚕️ HIPAA
  // .url("http://localhost:3000") // 🏠 Local deployment
  .credentials("<your-project-id>", "sk-lf-...")
  .build();

try {
  PromptMetaListResponse prompts = client.prompts().list();
} catch (LangfuseClientApiException error) {
  System.out.println(error.getBody());
  System.out.println(error.getStatusCode());
}
```

<a id="ingest-traces"></a>
## Ingest traces via the API

  The OpenTelemetry endpoint is the supported path for trace ingestion. The
  legacy Ingestion API is deprecated and is sunset on Langfuse Cloud on November 16, 2026 (2026-11-16); on self-hosted v4 it is unavailable once you run
  the default `events_only` write mode. Switch to the OpenTelemetry endpoint
  now. Follow the [custom ingestion migration
  guide](https://langfuse.com/integrations/native/opentelemetry/migration-to-v4) to map legacy
  events to v4-ready OTEL spans. This deprecation applies to trace and
  observation events. Current SDK score helpers send `score-create` events to
  the same endpoint; those events remain supported after the cutover.

- [OpenTelemetry Traces Ingestion Endpoint](https://api.reference.langfuse.com/#tag/opentelemetry/POST/api/public/otel/v1/traces) implements the OTLP/HTTP specification for trace ingestion, providing native OpenTelemetry integration for Langfuse Observability.
- (Sunset as of Nov 16, 2026) [Ingestion API](https://langfuse.com/faq/all/deprecated-api-migration#ingestion) allows trace ingestion using an API.

<a id="retrieve-data"></a>
## Retrieve data via the API

For new data extraction workflows, use the high-performance read APIs below. Each is designed around cursor-based pagination and selective field retrieval so you only fetch the columns you need.

| To retrieve...                                                                                                         | Use                                                     |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Row-level [observations](../../observability/concepts.md#observations-traces-and-sessions) (spans, generations, events) | [Observations API v2](#v2)                              |
| Score data (evaluations, annotations, API-ingested)                                                                    | [Scores API v3](#v3)                                    |
| Experiment runs and items                                                                                              | [Experiments API](#experiments)                         |
| Aggregated analytics (cost, usage, latency, volume)                                                                    | [Metrics API v2](../../metrics/features/metrics-api.md#v2) |

The deprecated trace, observation, score, and metrics read APIs are documented, with migration steps, in [Migration of deprecated APIs](https://langfuse.com/faq/all/deprecated-api-migration). Always include a bounded time range (e.g. `fromStartTime`/`toStartTime`) to keep each request fast.

<a id="v2"></a>
### Observations API v2

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4+ |

Retrieve [observation](../../observability/concepts.md#observations-traces-and-sessions) data (spans, generations, events) for custom workflows, evaluation pipelines, and analytics. For aggregated metrics (total cost, token counts, trace volumes grouped by user, model, or time period), use the [Metrics API](../../metrics/features/metrics-api.md) instead of fetching and aggregating raw rows yourself.

```
GET /api/public/v2/observations
```

**Data availability:** Data from older SDKs (`langfuse-python` < `4.7.0`, `langfuse-js` < `5.4.0`) or direct OpenTelemetry exporters that do not send `x-langfuse-ingestion-version: 4` can be delayed by up to 15 minutes on v2 endpoints. Upgrade to [Python SDK v4.7.0+](../../observability/sdks/upgrade-path/python-v3-to-v4.md) or [JS/TS SDK v5.4.0+](../../observability/sdks/upgrade-path/js-ts-v4-to-v5.md), or [set that header on your OTEL span exporter](https://langfuse.com/integrations/native/opentelemetry#real-time-ingestion) to see new data in real time. Details: [Versions & Compatibility](../../versions-and-compatibility.md#faq-delay).

On self-hosted Langfuse v3, use the v1 Observations API (`GET /api/public/observations`) instead; see the [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server).

The v2 Observations API is redesigned for high-performance retrieval, minimizing the work Langfuse performs per query. See the [v2 Observations API reference](https://api.reference.langfuse.com/#tag/observations/GET/api/public/v2/observations) for the full parameter and response schema.

<a id="upgrade-from-older-reads"></a>
#### Upgrade from older trace and observation reads

The [migration guide](https://langfuse.com/faq/all/deprecated-api-migration) maps every deprecated read endpoint (`/api/public/traces`, `/api/public/observations`, `/api/public/sessions`, ...) to its v2 replacement, with parameter mappings and before/after examples. Always include `fromStartTime` and `toStartTime` to keep each request bounded.

The v2 Observations API returns observation rows, not full trace objects. Group rows by `traceId` when you need to reconstruct trace activity, and use [Metrics API v2](../../metrics/features/metrics-api.md#v2) for aggregate reporting with trace-level dimensions such as `traceName`, `traceRelease`, or `traceVersion`. There is no get-by-id route on v2; for single-observation lookups, pass a URL-encoded `filter` condition on the `id` column instead.

<a id="logical-root-observations"></a>
#### Logical root observations

The v2 API distinguishes physical parentage from logical root status:

- `parentObservationId` identifies the physical parent observation. An empty value matches observations without a physical parent.
- `isRootObservation` is `true` when an observation has no physical parent or the SDK explicitly marked it as an application root.

An application-root observation can therefore have `isRootObservation: true` and a non-null `parentObservationId`. Use `isRootObservation` when you want application roots, and `parentObservationId` when you need to query the physical observation tree.

The logical-root filter assumes one exported application root per trace. If a trace has no exported root in this project — for example, its root lives in another service — `isRootObservation = true` will not match it; group by `traceId` when you need complete trace counts. Multiple matching roots indicate an integration issue.

<a id="field-groups"></a>
#### Selective field retrieval

Rather than returning every column on every row, the v2 API lets you request only the field groups you need as a comma-separated string:

```
?fields=core,basic,usage
```

| Group           | Fields                                                                                                                 |
| --------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `core`          | Always included: id, traceId, startTime, endTime, projectId, parentObservationId, type                                 |
| `basic`         | name, level, statusMessage, version, environment, bookmarked, public, userId, sessionId, isRootObservation             |
| `time`          | completionStartTime, createdAt, updatedAt                                                                              |
| `io`            | input, output                                                                                                          |
| `metadata`      | metadata                                                                                                               |
| `model`         | model, internalModelId, modelParameters                                                                                |
| `usage`         | usageDetails, inputUsage, outputUsage, totalUsage, costDetails, inputCost, outputCost, totalCost, usagePricingTierName |
| `prompt`        | promptId, promptName, promptVersion                                                                                    |
| `metrics`       | latency, timeToFirstToken                                                                                              |
| `trace_context` | tags, release, traceName                                                                                               |

If `fields` is not specified, `core` and `basic` are returned by default. Fields from groups you do not request are **absent** from the response, not `null`. The exception is `modelId`, `inputPrice`, `outputPrice`, and `totalPrice`, which are always present but only populated when the `model` group is selected. `inputPrice`, `outputPrice`, and `totalPrice` are returned as **strings** (e.g. `"0.000005"`) to preserve decimal precision; cast them to a numeric type in your pipeline.

The v2 API also returns I/O as raw strings instead of always parsing them as JSON; parse them in your pipeline when needed. (The `parseIoAsJson` parameter is deprecated: omit it or set it to `false`; `true` returns a `400`.)

<a id="observations-filters"></a>
#### Query parameters and filters

Requests need an API key with read access to traces. Bound every request with `fromStartTime` and `toStartTime`. The fixed parameters cover the common cases:

| Parameter             | Type                         | Matches                                                                                                     |
| --------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `fromStartTime`       | ISO 8601 datetime            | `startTime >=` value                                                                                        |
| `toStartTime`         | ISO 8601 datetime            | `startTime <` value                                                                                         |
| `traceId`             | string                       | Observations of one trace                                                                                   |
| `name`                | string                       | Exact observation name                                                                                      |
| `type`                | enum                         | `GENERATION`, `SPAN`, `EVENT`, `AGENT`, `TOOL`, `CHAIN`, `RETRIEVER`, `EVALUATOR`, `EMBEDDING`, `GUARDRAIL` |
| `level`               | enum                         | `DEBUG`, `DEFAULT`, `WARNING`, `ERROR`                                                                      |
| `userId`, `sessionId` | string                       | Exact match on the trace's user or session                                                                  |
| `environment`         | string, repeatable           | Any of the given environments                                                                               |
| `version`             | string                       | Exact match                                                                                                 |
| `parentObservationId` | string                       | Physical parent; an empty value matches observations without a parent                                       |
| `isRootObservation`   | `true` / `false`             | Logical root status, see [above](#logical-root-observations)                                                |
| `fields`              | comma-separated field groups | Which [field groups](#field-groups) to return                                                               |
| `expandMetadata`      | comma-separated keys         | Metadata keys to return untruncated (values are otherwise cut at 200 characters)                            |
| `limit`, `cursor`     | int (≤ 1,000), string        | [Pagination](#observations-pagination)                                                                      |

Everything else — tags, cost, latency, token counts, model, prompt, input/output text, metadata by key, negations, and multi-value matches — goes through the `filter` parameter: a URL-encoded JSON array of conditions with the same columns and operators the filter bar in the Langfuse UI uses. A condition in `filter` replaces the fixed parameter for the same field; the other fixed parameters still apply. A `startTime` condition replaces both `fromStartTime` and `toStartTime`.

Each condition is `{"type", "column", "operator", "value"}` (plus `"key"` for metadata). Columns include `id`, `type`, `name`, `traceId`, `traceName`, `startTime`, `endTime`, `environment`, `level`, `statusMessage`, `version`, `userId`, `sessionId`, `isRootObservation`, `tags`, `latency`, `timeToFirstToken`, `tokensPerSecond`, `inputTokens`, `outputTokens`, `totalTokens`, `inputCost`, `outputCost`, `totalCost`, `model`, `promptName`, `promptVersion`, `input`, `output`, and `metadata`. The operators depend on the condition type:

| `type`          | Operators                                                                                                                     | Typical columns                                        |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| `string`        | `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is not empty`                                               | `name`, `traceName`, `userId`, `sessionId`, `model`, … |
| `stringOptions` | `any of`, `none of`                                                                                                           | `type`, `level`, `environment`, `promptName`           |
| `arrayOptions`  | `any of`, `none of`, `all of`                                                                                                 | `tags`                                                 |
| `number`        | `=`, `>`, `<`, `>=`, `<=`                                                                                                     | `latency`, `totalCost`, `totalTokens`, …               |
| `datetime`      | `>`, `<`, `>=`, `<=`                                                                                                          | `startTime`, `endTime`                                 |
| `boolean`       | `=`, `<>`                                                                                                                     | `isRootObservation`                                    |
| `stringObject`  | `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is set`, `is not set`, with `key` naming the metadata field | `metadata`                                             |
| `numberObject`  | `=`, `>`, `<`, `>=`, `<=`, with `key` naming the metadata field                                                               | `metadata`                                             |
| `null`          | `is null`, `is not null`                                                                                                      | any nullable column                                    |

Each column accepts only the condition types and value formats below; anything else returns `400`.

- `number` values must be JSON numbers: `"value": 0.5`, not `"value": "0.5"`.
- On the observations list endpoints (`GET /api/public/v2/observations` and `GET /api/public/observations`), `metadata` accepts `stringObject` and `numberObject`; `booleanObject` and `categoryOptions` are rejected. `numberObject` compares the value as a number, e.g. `{"type":"numberObject","column":"metadata","key":"retries","operator":">=","value":3}`; observations where the key is missing or its value is not a number do not match. Booleans are compared as strings, so match them with `stringObject`, `=` and a string value, e.g. `{"type":"stringObject","column":"metadata","key":"cached","operator":"=","value":"true"}`.
- `input` and `output` accept only the `string` type (not `stringOptions` or `null`) and support `=` or `matches` (full-text search). Substring operators such as `contains`, `starts with`, and `ends with` work only when the same request also has an `=` or `matches` condition on `input` or `output`; on their own, they are rejected.

There is no fixed `tags` parameter: filter tags with `{"type":"arrayOptions","column":"tags","operator":"any of","value":["prod"]}`. A filter-bar expression such as _name does not contain "healthcheck"_ translates to:

```bash
curl -G \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v2/observations" \
  --data-urlencode 'fromStartTime=2025-12-15T00:00:00Z' \
  --data-urlencode 'toStartTime=2025-12-16T00:00:00Z' \
  --data-urlencode 'filter=[{"type":"string","column":"name","operator":"does not contain","value":"healthcheck"}]'
```

The complete list of columns and operators per type is in the [API reference](https://api.reference.langfuse.com/#tag/observations/GET/api/public/v2/observations) under the `filter` parameter.

<a id="observations-pagination"></a>
#### Cursor-based pagination

Instead of offset-based page numbers, the v2 API paginates with a cursor for consistent performance on large datasets:

1. Make your initial request with a `limit` parameter (default 50, max 1,000 — up from the v1 maximum of 100).
2. If more results exist, the response includes a `cursor` in the `meta` object.
3. Pass this cursor via the `cursor` parameter in your next request to continue where you left off.
4. Repeat until no `cursor` is returned (or `meta.cursor` is `null`) — you've reached the end.

  `limit` is a maximum. A page may contain fewer observations, including none,
  while `meta.cursor` is present. Continue using the cursor even when `data` is
  empty; the page length does not indicate completion.

Results are always sorted by `startTime` descending (newest first).

On Langfuse Cloud, requests count toward the general per-organization API rate limit (see the [API limits FAQ](https://langfuse.com/faq/all/api-limits)). Self-hosted instances have no enforced rate limits.

<a id="observations-examples"></a>
#### Examples

Get observations for a specific trace, then paginate with the returned cursor:

```bash
# Fetch a page for one trace
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v2/observations?fields=core,basic,usage&traceId=your-trace-id&limit=100"

# Response includes: "meta": { "cursor": "eyJsYXN0..." }
# Pass it back to fetch the next page
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v2/observations?fields=core,basic,usage&traceId=your-trace-id&limit=100&cursor=eyJsYXN0..."
```

Filter for logical roots with the first-class query parameter:

```bash
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v2/observations?isRootObservation=true&fromStartTime=2025-12-15T00:00:00Z&toStartTime=2025-12-16T00:00:00Z"
```

The advanced `filter` parameter supports the same field with boolean `=` and `<>` operators, e.g. a URL-encoded JSON value of `[{"type":"boolean","column":"isRootObservation","operator":"=","value":true}]`.

<a id="v3"></a>
### Scores API v3

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v3.179.0+ |

Retrieve score data (evaluations, annotations, and API-ingested scores) for custom workflows, evaluation pipelines, and analytics. For aggregated score metrics (e.g. average scores grouped by trace name, user, or time period), use the [Metrics API](../../metrics/features/metrics-api.md) instead.

```
GET /api/public/v3/scores
```

This section covers reading scores. Scores are created via `POST /api/public/scores` or the SDK helpers; see [scores via API/SDK](../../evaluation/evaluation-methods/scores-via-api-sdk.md). See the [v3 Scores API reference](https://api.reference.langfuse.com/#tag/scores/GET/api/public/v3/scores) for the full parameter and response schema.

<a id="scores-value"></a>
#### `value` field

Every score carries exactly one typed `value`. Its type is determined by the score's `dataType`:

| `dataType`    | `value` type | Notes                         |
| ------------- | ------------ | ----------------------------- |
| `NUMERIC`     | number       |                               |
| `BOOLEAN`     | boolean      |                               |
| `CATEGORICAL` | string       | The category                  |
| `TEXT`        | string       |                               |
| `CORRECTION`  | string       | Empty string if no correction |

If your pipeline handles mixed score types, branch on `dataType`.

<a id="scores-field-groups"></a>
#### Selective field retrieval

Responses always include a lean core (`id`, `projectId`, `name`, `value`, `dataType`, `source`, `timestamp`, `environment`, `createdAt`, `updatedAt`); opt into additional groups via a comma-separated `fields` parameter (unknown group names return HTTP 400):

```
?fields=details,subject,annotation
```

| Group        | Fields                                                   |
| ------------ | -------------------------------------------------------- |
| core         | Always included (see above)                              |
| `details`    | comment, configId, metadata                              |
| `subject`    | subject (the entity the score is attached to, see below) |
| `annotation` | authorUserId, queueId                                    |

<a id="scores-subject"></a>
#### `subject` object

Every score is attached to exactly one entity. Request the `subject` field group to see which one; it is discriminated by `kind`:

```json
{ "kind": "observation", "id": "obs-1", "traceId": "trace-1" }
```

- `kind: "trace"`: `id` is the trace ID
- `kind: "observation"`: `id` is the observation ID; includes the parent `traceId`
- `kind: "session"`: `id` is the session ID
- `kind: "experiment"`: `id` is the dataset run ID

<a id="scores-filtering"></a>
#### Filtering

- **Multi-value filters:** most filters accept comma-separated lists (`id`, `name`, `source`, `dataType`, `environment`, `configId`, `queueId`, `authorUserId`, `traceId`, `sessionId`, `observationId`, `experimentId`). Values within one parameter are OR-ed, parameters are AND-ed: `name=hallucination,toxicity&source=EVAL` returns eval scores named either `hallucination` or `toxicity`.
- **Value filters:** use `value` for exact matches (comma-separated, requires a single `dataType` of `NUMERIC`, `BOOLEAN`, or `CATEGORICAL`) or `valueMin`/`valueMax` for inclusive numeric range bounds (require `dataType=NUMERIC`).
- **Mutual exclusivity:** `traceId`, `sessionId`, and `experimentId` are mutually exclusive. `observationId` requires `traceId` because observation IDs are scoped to a trace.
- **Case-insensitive enums:** `source` and `dataType` accept any casing (`numeric` and `NUMERIC` are equivalent).
- **Timestamp bounds:** `fromTimestamp` is inclusive, `toTimestamp` is exclusive.

Invalid filter combinations are rejected with HTTP 400 rather than silently ignored. Pagination is cursor-based (default 50, max 100); pass the returned `meta.cursor` back with the same filter parameters to fetch the next page. For recurring full exports to your data warehouse, use the [scheduled blob storage export](export-to-blob-storage.md) instead of paginating through the API.

<a id="scores-examples"></a>
#### Examples

Pull failing evals within a numeric range:

```bash
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v3/scores?name=hallucination,toxicity&dataType=NUMERIC&valueMax=0.5"
```

Get scores for specific traces, including what they are attached to:

```bash
curl \
  -H "Authorization: Bearer sk-lf-..." \
  -H "langfuse-project-id: <your-project-id>" \
  "https://cloud.langfuse.com/api/public/v3/scores?traceId=trace-1,trace-2&fields=details,subject"
```

The generated SDK clients expose the same endpoint: `api.scores.get_many` in Python SDK v5+ and `api.scores.getMany` in JS/TS SDK v6+ (`api.scores_v3.get_many_v3` / `api.scoresV3.getManyV3` in earlier versions); see [Query via SDKs](query-via-sdks.md). Score creation uses separate SDK helpers (e.g. `create_score` in Python); this client is for reads.

<a id="experiments"></a>
### Experiments API

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4+ |

Retrieve experiment data for analysis, evaluation pipelines, notebooks, and CI/CD workflows. An experiment is a run of your application against test data; each experiment item represents one input, its expected output, and the actual output produced by your application. See the [Experiments API reference](https://api.reference.langfuse.com/#tag/experiments) for the full request and response contract.

| If you want to...                                                                           | Use                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Run experiments and ingest experiment data                                                  | [Experiment runner SDK](../../evaluation/experiments/experiments-via-sdk.md) or [Experiments via OpenTelemetry](../../evaluation/experiments/experiments-via-opentelemetry.md) |
| List experiment runs and their summaries                                                    | `GET /api/public/experiments?fromStartTime=2026-01-01T00:00:00Z`                                                                                                         |
| Retrieve experiment items and their inputs, outputs, expected outputs, metadata, and scores | `GET /api/public/experiment-items?fromStartTime=2026-01-01T00:00:00Z`                                                                                                    |
| Retrieve the complete trace and observation tree for an item                                | [Observations API v2](#v2), using the item's `traceId`                                                                                                                   |
| Query evaluation scores independently                                                       | [Scores API v3](#v3)                                                                                                                                                     |

The experiment endpoints support filtering, cursor-based pagination, and optional response fields; see the [Experiments API reference](https://api.reference.langfuse.com/#tag/experiments) for the available filters and response fields.

Experiment-level scores summarize the complete run, while item-level and trace-level scores evaluate individual experiment items. The Experiments API returns both levels in their corresponding responses; the [Scores API v3](#v3) is useful when scores are the primary data you want to query. To understand how datasets, experiments, items, traces, observations, and scores relate, see the [Experiments data model](../../evaluation/experiments/data-model.md).

<a id="alternatives"></a>
## Alternatives

You can also export data via:

- [Query via SDKs](query-via-sdks.md) - typed Python and JS/TS wrappers for the same endpoints
- [UI](export-from-ui.md) - manual batch-exports from the Langfuse UI
- [Blob Storage](export-to-blob-storage.md) - scheduled automated exports to cloud storage

## FAQ

- [Are there any limits to the Langfuse API?](https://langfuse.com/faq/all/api-limits)
- [Can I create read-only or scoped API keys?](https://langfuse.com/faq/all/read-only-api-keys)
- [How are multiple filters combined in the Langfuse API?](https://langfuse.com/faq/all/public-api-filter-combination)
- [How do I export a single trace or session?](https://langfuse.com/faq/all/export-single-trace-or-session)
- [How do I list prompts with a specific label?](https://langfuse.com/faq/all/list-prompts-by-label)
- [How do I migrate off the deprecated Langfuse APIs?](https://langfuse.com/faq/all/deprecated-api-migration)
- [I lost my Langfuse secret key. Can I retrieve it?](https://langfuse.com/faq/all/lost-secret-key)
- [What values can the observation level have?](https://langfuse.com/faq/all/observation-level-values)
- [Where can I find the API reference for self-hosted Langfuse?](https://langfuse.com/faq/all/self-hosting-api-reference)
- [Where do I find my Langfuse API keys?](https://langfuse.com/faq/all/where-are-langfuse-api-keys)
- [Why do I see 524 errors on Langfuse API calls?](https://langfuse.com/faq/all/api-524-http-errors)

[Ask another question](../../ask-ai.md)

<a id="related-api-resources"></a>
## Related API resources

- [Query via SDKs](query-via-sdks.md) — typed Python and JS/TS wrappers for the same endpoints
- [Metrics API v2](../../metrics/features/metrics-api.md#v2) — retrieve aggregated analytics
- [CLI](cli.md) — call the Public API from the terminal
- [MCP Server](mcp-server.md) — connect AI assistants to Langfuse data
- [Organization-level APIs](../../administration/scim-and-org-api.md) — provision projects, users (SCIM), and permissions
- [Instance Management API](https://langfuse.com/self-hosting/administration/instance-management-api) — administer organizations on self-hosted installations
- [Migration of deprecated APIs](https://langfuse.com/faq/all/deprecated-api-migration) — replacements for sunset read and ingestion endpoints
