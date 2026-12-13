# Full-Text Search

Full-text search lets you find all occurrences of a specific keyword or phrase across the inputs, outputs, and metadata of your traces and observations. This is especially useful when debugging complex applications where you remember a piece of content but not which trace it belongs to.

_[Video: Find traces with full-text search](https://static.langfuse.com/docs-videos/full-text-search-launch.mp4): Tracing page search bar: type “cracked bumper” and pick the full-text suggestion content:“cracked bumper” to search inputs and outputs. The table narrows to the matching rows; click one to open the generation in the peek panel._

## Search in the UI

Use the search bar above the traces and observations tables to search across `input` and `output` content. Matching traces and observations are returned so you can quickly locate the trace or observation you are looking for and combine search with the existing filters and time range selectors.

On the v4 Observations and Traces tables, full-text search is also available inline in the [Filter Search Bar](filter-search-bar.md), alongside structured filters like `level:ERROR` and `latency:>2`.

<a id="performance"></a>
## Performance

Search uses [ClickHouse full-text search](https://clickhouse.com/docs/engines/table-engines/mergetree-family/textindexes). Text indexes let Langfuse skip over data that cannot match a query before reading full observation payloads, which keeps search fast even for large projects with high-volume traces. You can read more in the [ClickHouse GA announcement](https://clickhouse.com/blog/full-text-search-ga-release).

Because these indexes are token-based, a query matches whole words rather than substrings within them — `error` matches `error` but not `errors` — and a multi-word query matches as a contiguous phrase.

<a id="api"></a>
## Search via the API

The [Observations API v2](../../api-and-data-platform/features/public-api.md#v2) supports a `matches` operator for token-based full-text search on `input`, `output`, and string `metadata` filters.

When building filters on `/api/public/v2/observations`, prefer `=` when you know the exact value and `matches` when you want token-based search:

- `matches` is **case-insensitive** for `input` and `output`, so `refund failed` can match `Refund Failed`.
- For metadata filters, `matches` is **case-sensitive** and applies to the string metadata value of the selected key.
- Substring operators such as `contains`, `starts with`, and `ends with` on `input` and `output` are rejected with `400` unless the same request also has an `=` or `matches` condition on `input` or `output`, because on their own they would require slow full-content scans. Use `matches` for token search on these fields instead.

Example `matches` filter for observation output:

```json
[
  {
    "type": "string",
    "column": "output",
    "operator": "matches",
    "value": "refund failed"
  }
]
```

Example exact metadata filter:

```json
[
  {
    "type": "stringObject",
    "column": "metadata",
    "key": "environment",
    "operator": "=",
    "value": "production"
  }
]
```

Pass the JSON array as the URL-encoded `filter` query parameter on `GET /api/public/v2/observations`. See the [Observations API v2 docs](../../api-and-data-platform/features/public-api.md#v2) and the [API reference](https://api.reference.langfuse.com/#tag/observations/GET/api/public/v2/observations) for the full filter schema.
