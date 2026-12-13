# Experiments via OpenTelemetry

Attach experiment metadata to [OpenTelemetry](https://langfuse.com/integrations/native/opentelemetry) spans so Langfuse groups those traces as an experiment run.

  **Using Python or TypeScript?** Use [Experiments via SDK](experiments-via-sdk.md).
  The Langfuse SDKs set these attributes automatically.

See the [Experiments data model](data-model.md) for how datasets, experiment runs, items, traces, and scores relate.

<a id="ingest-experiment-spans"></a>
## Ingest experiment spans

Set experiment and item attributes on your OTEL spans so Langfuse can synthesize them as one experiment. The attribute list, baggage propagation pattern, and per-item loop live in the OpenTelemetry integration docs:

- [Ingest experiment spans with OpenTelemetry](https://langfuse.com/integrations/native/opentelemetry/experiments)

After traces land, use the [Experiments API](../../api-and-data-platform/features/public-api.md#experiments) to list runs and fetch items.
