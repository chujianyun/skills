# Experiments Data Model

This page describes the data model for experiment-related objects in Langfuse. For an overview of how these objects work together, see the [Concepts](../concepts.md) page. For score and score config objects, see the [Scores data model](../scores/data-model.md).

For detailed reference please refer to

- the [Python SDK reference](https://python.reference.langfuse.com)
- the [JS/TS SDK reference](https://js.reference.langfuse.com)
- the [API reference](https://api.reference.langfuse.com)

<a id="how-experiments-are-created"></a>
## How experiments are created

You create experiment runs in Langfuse through one of these paths:

| Path                                                                                        | Use when                                                                                         |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| [Experiments via SDK](experiments-via-sdk.md)                     | Python or JS/TS Experiment runner                                                                |
| [Experiments via UI](experiments-via-ui.md)                       | Prompt or model experiments from the dataset page                                                |
| [Experiments via OpenTelemetry](experiments-via-opentelemetry.md) | Direct OTEL ingestion: other languages, custom OTLP pipelines, or re-ingesting experiment traces |

To **read** experiment runs, items, and scores after they exist, use the [Experiments API](../../api-and-data-platform/features/public-api.md#experiments). There is no public REST endpoint for creating new experiment runs; the legacy `POST /api/public/dataset-run-items` path is deprecated.

## Objects

<a id="datasets"></a>
### Datasets

Datasets are a collection of inputs and, optionally, expected outputs that can be used during Dataset runs.

`Dataset`s are a collection of `DatasetItem`s.

```mermaid
classDiagram
direction LR
    class Dataset {
        name
        description
        metadata
    }

    class DatasetItem {
        datasetName
        input
        expectedOutput
        metadata
        sourceTraceId
        sourceObservationId
        id
        status
    }

    Dataset "1" --> "n" DatasetItem
```

<a id="dataset-object"></a>
#### Dataset object

| Attribute                 | Type   | Required | Description                                 |
| ------------------------- | ------ | -------- | ------------------------------------------- |
| `id`                      | string | Yes      | Unique identifier for the dataset           |
| `name`                    | string | Yes      | Name of the dataset                         |
| `description`             | string | No       | Description of the dataset                  |
| `metadata`                | object | No       | Additional metadata for the dataset         |
| `remoteExperimentUrl`     | string | No       | Webhook endpoint for triggering experiments |
| `remoteExperimentPayload` | object | No       | Payload for triggering experiments          |

<a id="datasetitem-object"></a>
#### DatasetItem object

| Attribute             | Type          | Required | Description                                                                                                                                                          |
| --------------------- | ------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                  | string        | Yes      | Unique identifier for the dataset item. Dataset items are upserted on their id. Id needs to be unique (project-level) and cannot be reused across datasets.          |
| `datasetId`           | string        | Yes      | ID of the dataset this item belongs to                                                                                                                               |
| `input`               | object        | No       | Input data for the dataset item                                                                                                                                      |
| `expectedOutput`      | object        | No       | Expected output data for the dataset item                                                                                                                            |
| `metadata`            | object        | No       | Additional metadata for the dataset item                                                                                                                             |
| `mediaReferences`     | object[]      | No       | Resolved media references found in `input`, `expectedOutput`, and `metadata`. Included on SDK dataset fetches and API responses that include resolved dataset media. |
| `sourceTraceId`       | string        | No       | ID of the source trace to link this dataset item to                                                                                                                  |
| `sourceObservationId` | string        | No       | ID of the source observation to link this dataset item to                                                                                                            |
| `status`              | DatasetStatus | No       | Status of the dataset item. Defaults to ACTIVE for newly created items. Possible values: `ACTIVE`, `ARCHIVED`                                                        |

<a id="datasetitemmediareference-object"></a>
#### DatasetItemMediaReference object

Dataset item media references point from a stored media token in `input`, `expectedOutput`, or `metadata` to a signed media download URL.

| Attribute         | Type   | Required       | Description                                                                                                                                 |
| ----------------- | ------ | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `field`           | string | Yes            | Field enum for the dataset item property containing the reference. One of `input`, `expected_output` (for `expectedOutput`), or `metadata`. |
| `referenceString` | string | Yes            | Original Langfuse media reference string stored in the dataset item.                                                                        |
| `jsonPath`        | string | Yes            | JSONPath of the string holding the reference inside the field, for example `$['image']`.                                                    |
| `media`           | object | Yes (nullable) | Resolved media metadata. `null` if the referenced media does not exist or has not been uploaded successfully.                               |

The nested `media` object contains `mediaId`, `contentType`, `contentLength`, `url`, and `urlExpiry`. The `url` is a signed download URL and should be used before its expiration date. To refresh the signed URL, refetch the dataset.

<a id="datasetrun-experiment-run"></a>
### DatasetRun (Experiment Run)

Dataset runs are used to run a dataset through your LLM application and optionally apply evaluation methods to the results. This is often referred to as Experiment run.

<br />

```mermaid
classDiagram
direction LR
    class DatasetRun {
        id
        name
        description
        metadata
        datasetId
    }

    DatasetRun "1" --> "n" DatasetRunItem

    class DatasetRunItem {
        id
        datasetRunId
        datasetItemId
        traceId
        observationId
    }
```

<a id="datasetrun-object"></a>
#### DatasetRun object

| Attribute     | Type   | Required | Description                             |
| ------------- | ------ | -------- | --------------------------------------- |
| `id`          | string | Yes      | Unique identifier for the dataset run   |
| `name`        | string | Yes      | Name of the dataset run                 |
| `description` | string | No       | Description of the dataset run          |
| `metadata`    | object | No       | Additional metadata for the dataset run |
| `datasetId`   | string | Yes      | ID of the dataset this run belongs to   |

Experiment metadata and description describe the entire run, not individual
items. The Python and JS/TS Experiment runners propagate experiment metadata
to child observations, but set description directly on experiment-item root
observations without propagating it to children. Keep each field consistent
across the observations that carry it. For direct ingestion, follow the
[OpenTelemetry experiment attribute guide](https://langfuse.com/integrations/native/opentelemetry/experiments).

<a id="datasetrunitem-object"></a>
#### DatasetRunItem object

| Attribute       | Type   | Required | Description                                |
| --------------- | ------ | -------- | ------------------------------------------ |
| `id`            | string | Yes      | Unique identifier for the dataset run item |
| `datasetRunId`  | string | Yes      | ID of the dataset run this item belongs to |
| `datasetItemId` | string | Yes      | ID of the dataset item to link to this run |
| `traceId`       | string | Yes      | ID of the trace to link to this run        |
| `observationId` | string | No       | ID of the observation to link to this run  |

Langfuse currently assumes that experiments do not contain repetitions: each dataset item appears once per experiment. Accordingly, reads surface at most one experiment item per dataset item within an experiment. Repetition support is tracked in [#5855](https://github.com/langfuse/langfuse/issues/5855).

Most of the time, we recommend that DatasetRunItems reference TraceIDs directly. The reference to ObservationID exists for backwards compatibility with older SDK versions.

<a id="end-to-end-data-relations"></a>
### End to End Data Relations

An experiment can combine a few Langfuse objects:

- `DatasetRuns` (or Experiment runs) are created by looping through all or selected `DatasetItem`s of a `Dataset` with your LLM application.
- For each `DatasetItem` passed into the LLM application as an Input a `DatasetRunItem` & a `Trace` are created.
- Optionally `Score`s can be added to the `Trace`s to evaluate the output of the LLM application during the `DatasetRun`.

<br />

```mermaid
classDiagram
direction LR
	namespace Datasets {
        class Dataset {
        }
        class DatasetItem {
        }
    }
    namespace DatasetRuns {
        class DatasetRun {
        }
        class DatasetRunItem {
        }
    }
    namespace Observability {
        class Trace {
        }
        class Observation {
        }
        }
    namespace Evals {
        class Score {
        }
    }


    class DatasetRun {
    }

    class DatasetRunItem {
    }

    class Dataset {
    }

    class DatasetItem {
    }

    class Trace {
	    input
	    output
    }

    class Observation {
        input
	    output
    }

    class Score {
	    name
	    value
	    comment
    }

    Dataset "1" --> "n" DatasetItem
    Dataset "1" --> "n" DatasetRun
    DatasetRun "1" --> "n" DatasetRunItem
    DatasetRunItem "1" --> "1" DatasetItem
    Trace "1" --> "n" Observation
    DatasetRunItem "1" --> "1" Trace
    DatasetRunItem "1" --> "0..1" Observation
    Observation "1" --> "n" Score
    Trace "1" --> "n" Score
```

See the [Concepts page](../concepts.md) for more information on how these objects work together conceptually.
See the [observability core concepts page](../../observability/concepts.md) for more details on traces and observations.
See the [Scores data model](../scores/data-model.md) for more details on score and score config objects.

<a id="function-definitions"></a>
## Function Definitions

When running experiments via the SDK, you define **task** and **evaluator** functions. These are user-defined functions that the experiment runner calls for each dataset item. For more information on how experiments work conceptually, see the [Concepts page](../concepts.md).

<a id="task"></a>
### Task

A task is a function that takes a dataset item and returns an output during an experiment run.

See SDK references for function signatures and parameters:

- [Python SDK: `TaskFunction`](https://python.reference.langfuse.com/langfuse/experiment#TaskFunction)
- [JS/TS SDK: `ExperimentTask`](https://js.reference.langfuse.com/types/_langfuse_client.ExperimentTask.html)

<a id="evaluator"></a>
### Evaluator

An evaluator is a function that scores the output of a task for a single dataset item. Evaluators receive the input, output, expected output, and metadata, and return an `Evaluation` object that becomes a Score in Langfuse.

See SDK references for function signatures and parameters:

- [Python SDK: `EvaluatorFunction`](https://python.reference.langfuse.com/langfuse/experiment#EvaluatorFunction)
- [JS/TS SDK: `Evaluator`](https://js.reference.langfuse.com/types/_langfuse_client.Evaluator.html)

<a id="run-evaluator"></a>
### Run Evaluator

A run evaluator is a function that assesses the full experiment results and computes aggregate metrics. When run on Langfuse datasets, the resulting scores are attached to the dataset run.

See SDK references for function signatures and parameters:

- [Python SDK: `RunEvaluatorFunction`](https://python.reference.langfuse.com/langfuse/experiment#RunEvaluatorFunction)
- [JS/TS SDK: `RunEvaluator`](https://js.reference.langfuse.com/types/_langfuse_client.RunEvaluator.html)

For detailed usage examples of tasks and evaluators, see [Experiments via SDK](experiments-via-sdk.md). For ingesting experiment traces without the SDK, see [Experiments via OpenTelemetry](experiments-via-opentelemetry.md).

<a id="local-datasets"></a>
## Local Datasets

With Langfuse v4 and the current SDKs, [experiments on local data](experiments-via-sdk.md) appear under **Experiments** without a hosted dataset. Each task execution also creates a trace for debugging. See [Compare experiments](compare-experiments.md).
