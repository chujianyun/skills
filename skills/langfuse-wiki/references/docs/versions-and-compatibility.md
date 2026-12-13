# Versions & Compatibility

Reference for how Langfuse's server, SDK, and API versions relate across Langfuse Cloud and self-hosted deployments.

- [Langfuse Cloud](https://langfuse.com/changelog/2026-08-17-langfuse-v4): v4 only since November 16, 2026. Legacy APIs, features, and ingestion were removed that day.
- [Self-hosted Langfuse](https://langfuse.com/self-hosting/upgrade/upgrade-guides/upgrade-v3-to-v4): v4 has been generally available since July 29, 2026. Langfuse v3 receives security patches through January 2027.

[Langfuse v4](https://langfuse.com/changelog/2026-08-17-langfuse-v4) is generally available: self-hosted deployments upgrade with the [v3 to v4 migration guide](https://langfuse.com/self-hosting/upgrade/upgrade-guides/upgrade-v3-to-v4), and Langfuse Cloud has been v4 only since November 16, 2026 (2026-11-16), when the remaining legacy APIs and ingestion paths were removed.

**The compatibility rule:** each Langfuse server major version aims to support the current and the previous SDK major version of each language. New SDK versions require a recent server version, as some features may not be available on older servers; see the [feature availability matrix](#sdk-server).

We try very hard to uphold this rule. v4 breaks backwards compatibility with older SDKs; see the [Langfuse v4 page](https://langfuse.com/changelog/2026-08-17-langfuse-v4) for all information.

| Deployment                         | How versioning works                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Langfuse Cloud**                 | Always runs the latest Langfuse version; server versions are managed for you. Only your SDK version and the API endpoints you call matter; the self-hosted server minimums on this page do not apply. Breaking removals happen on published dates.                                                                                                                                                                                                                                                                 |
| **Self-hosted (OSS & Enterprise)** | You choose when to upgrade the server. New capabilities are battle-tested on Langfuse Cloud before they ship in a self-hosted release, so Cloud can run ahead of the latest self-hosted version. SDK majors require the minimum server versions in the [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server); breaking removals only happen in major server releases (see the [versioning policy](https://langfuse.com/self-hosting/upgrade/versioning) and [upgrade documentation](https://langfuse.com/self-hosting/upgrade)). |

<a id="versions"></a>
## Langfuse versions

Every Langfuse component (server, SDKs, and APIs) moves through these lifecycle stages:

| Stage           | Meaning                                                                                          |
| --------------- | ------------------------------------------------------------------------------------------------ |
| **Preview**     | New capabilities that are production-ready, but interfaces or API design may still change.       |
| **GA**          | Recommended and fully supported, including security patches.                                     |
| **Deprecated**  | Still works but is superseded; removal is noted in the matrix below. Migrate to the replacement. |
| **End of life** | Unsupported, no security patches.                                                                |

SDKs follow [semantic versioning](https://semver.org/). New features and bug fixes land in the latest major; older majors that have not reached end of life only receive critical bug and security fixes.

<a id="ga"></a>
## GA versions

| Component       | GA version | Package / repo                                                                                                                                                                                                                                                                          | Notes                                                                                                                                                                                             |
| --------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Server          | v4         | [langfuse/langfuse](https://github.com/langfuse/langfuse/releases) [Langfuse server release](https://github.com/langfuse/langfuse/releases) | [Observations-first data model](https://langfuse.com/changelog/2026-08-17-langfuse-v4#what-changed); self-hosted v3 receives security patches through January 31, 2027, then reaches end of life                                               |
| Python SDK      | v5         | [`langfuse`](https://pypi.org/project/langfuse/) [PyPI langfuse](https://pypi.org/project/langfuse/)                                                              | OpenTelemetry-based since v3. Requires Python 3.11+ and Langfuse Cloud or self-hosted Langfuse v4.59.0+; see the [v4 → v5 migration guide](observability/sdks/upgrade-path/python-v4-to-v5.md). |
| JS/TS SDK       | v6         | [`@langfuse/*`](https://www.npmjs.com/package/@langfuse/tracing) [NPM @langfuse/tracing](https://www.npmjs.com/package/@langfuse/tracing)                  | OpenTelemetry-based since v4. Requires Node.js 22+ and Langfuse Cloud or self-hosted Langfuse v4.59.0+; see the [v5 → v6 migration guide](observability/sdks/upgrade-path/js-ts-v5-to-v6.md).      |
| Other languages | n/a        | [OpenTelemetry](https://langfuse.com/integrations/native/opentelemetry)                                                                                                                                                                                                                                     | Any OTel SDK to the Langfuse OTel endpoint                                                                                                                                                        |

<a id="sdk-server"></a>
## Feature availability matrix

Langfuse Cloud has been v4 only since November 16, 2026 (2026-11-16). The v3 column shows what Langfuse Cloud v3 supported before then. Rows marked Removed in the v4 column stopped working that day. Click a row for details.

Self-hosting Langfuse? Use the [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server) instead; it covers each server version and the minimum server version per SDK.

| Feature                                                                                                 | Langfuse Cloud v3 (Removed Nov 16, 2026)             | Langfuse Cloud v4 (GA)                                          |
| ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| **Python** ([Upgrade guide](observability/sdks/upgrade-path/index.md))                                      |                                                                 |                                                                 |
| Python SDK v5                                                                                           | Unsupported           | Full                  |
| Python SDK v4                                                                                           | Full                  | Full                  |
| Python SDK v3                                                                                           | Full                  | Deprecated      |
| Python SDK v2                                                                                           | Full                  | Deprecated      |
| Python SDK v1                                                                                           | Unsupported           | Unsupported           |
| **JS/TS** ([Upgrade guide](observability/sdks/upgrade-path/index.md))                                       |                                                                 |                                                                 |
| JS/TS SDK v6                                                                                            | Unsupported           | Full                  |
| JS/TS SDK v5                                                                                            | Full                  | Full                  |
| JS/TS SDK v4                                                                                            | Full                  | Deprecated      |
| JS/TS SDK v3 / v2                                                                                       | Full                  | Deprecated      |
| JS/TS SDK v1                                                                                            | Unsupported           | Unsupported           |
| **Third-party instrumentation** ([OpenTelemetry docs](https://langfuse.com/integrations/native/opentelemetry))              |                                                                 |                                                                 |
| OpenTelemetry<br />`/api/public/otel/v1/traces`                                                         | Full                  | Full                  |
| Direct scores ingestion<br />`/api/public/scores`                                                       | Full                  | Full                  |
| SDK scores ingestion<br />`score-create` via `/api/public/ingestion`                                    | Full                  | Full                  |
| Legacy trace and observation events<br />`/api/public/ingestion`                                        | Full                  | Removed               |
| **Read APIs** ([Public API docs](api-and-data-platform/features/public-api.md))                      |                                                                 |                                                                 |
| Observations API v2 & Metrics API v2<br />`/api/public/v2/...`                                          | Full                  | Full                  |
| Scores API v3<br />`/api/public/v3/scores`                                                              | Full                  | Full                  |
| Deprecated read APIs<br />`traces, observations, sessions, scores, metrics, dataset runs`               | Full                  | Removed               |
| **Integrations & exports** ([Export docs](api-and-data-platform/features/export-to-blob-storage.md)) |                                                                 |                                                                 |
| [Blob storage export](api-and-data-platform/features/export-to-blob-storage.md)                      | Traces & observations | Enriched observations |
| [PostHog integration](https://langfuse.com/integrations/analytics/posthog)                                                  | Traces & observations | Enriched observations |
| [Mixpanel integration](https://langfuse.com/integrations/analytics/mixpanel)                                                | Traces & observations | Enriched observations |
| Legacy export source (traces and observations)                                                          | Full                  | Removed               |
| **Evaluations** ([LLM-as-a-judge docs](evaluation/evaluation-methods/llm-as-a-judge.md))             |                                                                 |                                                                 |
| Observation-level evaluators                                                                            | Full                  | Full                  |
| Legacy trace evaluators (v3)                                                                            | Full                  | Removed               |
| [Trace evaluations (v4)](evaluation/concepts.md#evaluation-targets)                             | Unsupported           | Beta               |

### Python SDK v5

GA. Requires Langfuse v4 (self-hosted: v4.59.0 or later). The SDK sends spans with the v4 ingestion header and uses only the v4 Public API (Observations API v2, Metrics API v2, Scores API v3, Experiments API). The deprecated read APIs are not included. See the [Python v4 → v5 upgrade guide](observability/sdks/upgrade-path/python-v4-to-v5.md).

### JS/TS SDK v6

GA. Requires Langfuse v4 (self-hosted: v4.59.0 or later). The SDK sends spans with the v4 ingestion header and uses only the v4 Public API (Observations API v2, Metrics API v2, Scores API v3, Experiments API). The deprecated read APIs are not included. See the [JS/TS v5 → v6 upgrade guide](observability/sdks/upgrade-path/js-ts-v5-to-v6.md).

### Python SDK v3

Deprecated. Upgrade to [Python SDK v4](observability/sdks/upgrade-path/python-v3-to-v4.md).

**Limitations:**

| Capability                      | Langfuse Cloud v3                                 | Langfuse Cloud v4                                                          |
| ------------------------------- | ------------------------------------------------- | -------------------------------------------------------------------------- |
| Tracing (OpenTelemetry)         | Supported                                         | Supported (data delayed up to 15 min; Python SDK v4 ≥ 4.7.0 for real time) |
| Datasets & experiments          | Datasets only (experiments require Python SDK v4) | Datasets only (experiments require Python SDK v4)                          |
| Public API & querying (`api.*`) | Supported                                         | Deprecated read APIs removed on November 16, 2026 (2026-11-16)                          |

### Python SDK v2

Deprecated. Upgrade via the [SDK upgrade paths](observability/sdks/upgrade-path/index.md).

**Limitations:**

| Capability                       | Langfuse Cloud v3                                 | Langfuse Cloud v4                                             |
| -------------------------------- | ------------------------------------------------- | ------------------------------------------------------------- |
| Tracing (legacy batch ingestion) | Supported                                         | Removed on November 16, 2026 (2026-11-16); trace ingestion stopped working |
| Score ingestion                  | Supported                                         | Supported                                                     |
| Datasets & experiments           | Datasets only (experiments require Python SDK v4) | Datasets only (experiments require Python SDK v4)             |
| Public API & querying (`api.*`)  | Supported                                         | Deprecated read APIs removed on November 16, 2026 (2026-11-16)             |

### JS/TS SDK v4

Deprecated. Upgrade to [JS/TS SDK v5](observability/sdks/upgrade-path/js-ts-v4-to-v5.md).

**Limitations:**

| Capability                      | Langfuse Cloud v3                                | Langfuse Cloud v4                                                         |
| ------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------- |
| Tracing (OpenTelemetry)         | Supported                                        | Supported (data delayed up to 15 min; JS/TS SDK v5 ≥ 5.4.0 for real time) |
| Datasets & experiments          | Datasets only (experiments require JS/TS SDK v5) | Datasets only (experiments require JS/TS SDK v5)                          |
| Public API & querying (`api.*`) | Supported                                        | Deprecated read APIs removed on November 16, 2026 (2026-11-16)                         |

### JS/TS SDK v3 / v2

Deprecated. Upgrade via the [SDK upgrade paths](observability/sdks/upgrade-path/index.md).

**Limitations:**

| Capability                       | Langfuse Cloud v3                                | Langfuse Cloud v4                                             |
| -------------------------------- | ------------------------------------------------ | ------------------------------------------------------------- |
| Tracing (legacy batch ingestion) | Supported                                        | Removed on November 16, 2026 (2026-11-16); trace ingestion stopped working |
| Score ingestion                  | Supported                                        | Supported                                                     |
| Datasets & experiments           | Datasets only (experiments require JS/TS SDK v5) | Datasets only (experiments require JS/TS SDK v5)              |
| Public API & querying (`api.*`)  | Supported                                        | Deprecated read APIs removed on November 16, 2026 (2026-11-16)             |

### OpenTelemetry

GA. Any OpenTelemetry SDK can export to the OTLP endpoint, available since OSS [3.22.0](https://github.com/langfuse/langfuse/releases/tag/v3.22.0). On Langfuse v4, send the `x-langfuse-ingestion-version: 4` header on your span exporter to see data in real time; without it, data can be delayed by up to 15 minutes. (Langfuse SDKs at Python ≥ 4.7.0 / JS ≥ 5.4.0 qualify for real time automatically; self-hosted deployments can set `LANGFUSE_MIGRATION_V4_NATIVE_OTEL_BEHAVIOUR=direct` to make all OTLP ingestion real time without the header.) See the [OpenTelemetry setup guide](https://langfuse.com/integrations/native/opentelemetry).

### Legacy trace and observation events

Deprecated. Trace, span, and generation events via the legacy batch ingestion API are not supported on the v4 data model: Langfuse Cloud stopped accepting them on November 16, 2026 (2026-11-16), on self-hosted Langfuse v4 in `events_only` mode they are rejected. The same applies to the older `POST /api/public/traces`, `/spans`, `/generations`, and `/events` endpoints. Migrate to [OpenTelemetry ingestion](https://langfuse.com/faq/all/deprecated-api-migration#ingestion).

### Observations API v2 & Metrics API v2

GA. Requires Langfuse v4. See the [Observations API v2](api-and-data-platform/features/public-api.md#v2) and [Metrics API v2](metrics/features/metrics-api.md#v2) docs.

- **Via SDK:** these are the default resources (`api.observations`, `api.metrics`) in Python SDK v4+ and JS/TS SDK v5+. On OSS v3, the defaults fail; with Python SDK v4 / JS/TS SDK v5, use `api.legacy.observations_v1` / `api.legacy.metrics_v1` (Python) or `api.legacy.observationsV1` / `api.legacy.metricsV1` (JS/TS).
- **Via REST:** `GET /api/public/v2/observations?fromStartTime={datetime}&toStartTime={datetime}` and `GET /api/public/v2/metrics?query={json}`.
- **Data freshness:** data from older SDKs (Python < 4.7.0, JS < 5.4.0) or OTel exporters without the `x-langfuse-ingestion-version: 4` header can appear on these APIs with up to a 10-minute delay. Upgrade to Python SDK ≥ 4.7.0 / JS SDK ≥ 5.4.0 (or set the header) for real-time data.

### Deprecated read APIs

Deprecated. Removed on Langfuse v4 and on Langfuse Cloud on November 16, 2026 (2026-11-16). The [migration guide](https://langfuse.com/faq/all/deprecated-api-migration) is the canonical per-endpoint mapping with parameter tables and before/after examples; it also documents the [deprecated endpoints](https://langfuse.com/faq/all/deprecated-api-migration#endpoints) themselves.

| Deprecated `GET` endpoints                                  | Replacement                                                                                |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `/api/public/observations`, `/api/public/observations/{id}` | [Observations API v2](https://langfuse.com/faq/all/deprecated-api-migration#observations)                      |
| `/api/public/traces`, `/api/public/traces/{id}`             | [Observations API v2, filtered by `traceId`](https://langfuse.com/faq/all/deprecated-api-migration#traces)     |
| `/api/public/sessions`, `/api/public/sessions/{id}`         | [Observations API v2, filtered by `sessionId`](https://langfuse.com/faq/all/deprecated-api-migration#sessions) |
| `/api/public/scores`, `/api/public/v2/scores` (+ `/{id}`)   | [Scores API v3](https://langfuse.com/faq/all/deprecated-api-migration#scores)                                  |
| `/api/public/metrics`, `/api/public/metrics/daily`          | [Metrics API v2](https://langfuse.com/faq/all/deprecated-api-migration#metrics)                                |
| `/api/public/datasets/{name}/runs` (+ `/{runName}`)         | [Experiments API](https://langfuse.com/faq/all/deprecated-api-migration#dataset-runs)                          |
| `/api/public/dataset-run-items`                             | [Experiment Items API](https://langfuse.com/faq/all/deprecated-api-migration#dataset-runs)                     |

### Legacy trace evaluators (v3)

Deprecated. Replaced by [trace evaluations (v4)](evaluation/concepts.md#evaluation-targets) (beta). Legacy trace evaluators (v3) stopped running on Langfuse Cloud on November 16, 2026 (2026-11-16), and on self-hosted Langfuse v4 in `events_only` mode they no longer produce results. To keep an existing evaluator, [migrate it to an observation-level evaluator](https://langfuse.com/faq/all/llm-as-a-judge-migration).

### Legacy export source (traces and observations)

Deprecated. Exports built on the legacy "traces and observations" source are replaced by the enriched observations source (v4 data model). On Langfuse Cloud, projects created on or after 2026-05-20 cannot select legacy sources, new legacy export integrations cannot be created since 2026-06-22, and remaining legacy exports were switched to the enriched source automatically on November 16, 2026 (2026-11-16).

<a id="faq"></a>
## Frequently asked questions

<a id="faq-cloud"></a>
### I'm on Langfuse Cloud, which versions do I need to care about?

Only your SDK version and the API endpoints you call. Langfuse Cloud always runs the latest server version, so self-hosted server minimums never apply to you. Keep your SDKs on the GA major version (Python v5, JS/TS v6). The deprecated endpoints were removed on November 16, 2026 (2026-11-16).

<a id="faq-new-sdk-old-server"></a>
### I self-host Langfuse v3 and upgraded to Python SDK v4 / JS SDK v5, what works?

Tracing, prompt management, datasets, and scores work fully (server ≥ 3.63.0). The default `api.observations` and `api.metrics` resources call v2 endpoints that require Langfuse v4; use the `api.legacy.*` resources until you upgrade your server to v4. Python SDK v5 and JS/TS SDK v6 require Langfuse v4, so stay on Python SDK v4 / JS SDK v5 until you upgrade your server. The [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server) has the full picture per server version.

<a id="faq-delay"></a>
### My data takes minutes to show up in the UI, why?

On the v4 data model, data from Python SDK < 4.7.0, JS SDK < 5.4.0, or OTel exporters without the `x-langfuse-ingestion-version: 4` header can be delayed by up to 15 minutes. Upgrade to Python SDK ≥ 4.7.0 / JS SDK ≥ 5.4.0 (or set the header) for real-time data.

<a id="faq-cloud-cutover"></a>
### When do old SDKs stop working on Langfuse Cloud?

Python SDK v2 and JS/TS SDK v3 (and older) send traces via the legacy batch ingestion API, which is removed on Langfuse Cloud as of November 16, 2026 (2026-11-16). Upgrade to the GA SDK majors now; see the [SDK upgrade paths](observability/sdks/upgrade-path/index.md).

<a id="faq-server-upgrade"></a>
### Does upgrading my self-hosted server break my SDKs?

Each server major supports the current and previous SDK major of each language. Upgrading v3 → v4 keeps Python SDK v3+/v4 and JS SDK v4/v5 working (older SDKs lose real-time visibility; Python v2 / JS v3 trace ingestion is not supported on v4). After upgrading to v4, you can also upgrade to Python SDK v5 and JS SDK v6, which require Langfuse v4. Check the [self-hosted compatibility matrix](https://langfuse.com/self-hosting/upgrade/versioning#sdk-server) before upgrading.

[Ask another question](ask-ai.md)
