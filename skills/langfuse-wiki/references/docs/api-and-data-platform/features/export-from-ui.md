# Export Data from UI

Langfuse is [open-source](https://langfuse.com/open-source) and data tracked with Langfuse is open. Export your observability data for analysis, fine-tuning, model training, or integration with external tools.

Most tables in Langfuse support batch-exports. All filters applied to the table will be applied to the export.

Custom column configuration in the frontend does not affect the exported data, all columns are always exported.

Available export formats:

- CSV
- JSON

_[Video: Export observations as CSV](https://static.langfuse.com/docs-videos/export-generations-csv.mp4): Tracing table. Search name:draft-reply latency:>2 to filter the rows, then click the export button at the top right > “As CSV”. A toast confirms the export was queued; “View exports” opens Project Settings > “Exports”, where the finished CSV is listed as Completed with a “Download” button._

## Alternatives

You can also export data via:

- [Blob Storage](export-to-blob-storage.md) - Scheduled automated exports to cloud storage
- [SDKs/API](public-api.md) - Programmatic access using Langfuse SDKs or API
- [Metrics API](../../metrics/features/metrics-api.md) - Query aggregated metrics (cost, token usage, scores) for use in external BI tools
