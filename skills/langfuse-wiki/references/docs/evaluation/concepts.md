# Core concepts

This page explains how evaluation works in Langfuse: [scores](#scores), [evaluation methods](#evaluation-methods), [evaluation targets](#evaluation-targets), [evaluating production traffic](#evaluating-production-traffic), and [evaluating experiments](#experiments).

If you are still deciding _what_ to measure, [Choosing what to evaluate in the Langfuse Academy](https://langfuse.com/academy/evaluate/choosing-what-to-evaluate) works through how to turn observed failures into a small set of metrics, and [Writing good evaluators](https://langfuse.com/academy/evaluate/writing-evaluators) covers how to make those checks trustworthy.

<a id="the-evaluation-loop"></a>
## The evaluation loop

LLM applications improve through a continuous [loop of testing and monitoring](https://langfuse.com/academy/ai-engineering-loop):

- **[Evaluating experiments](https://langfuse.com/academy/evaluate)** (also called _offline evaluation_) tests your application against a fixed [dataset](experiments/datasets.md) before you deploy. You run a change across test cases, inspect the [scores](#scores), and iterate until it is ready to ship.
- **[Evaluating production traffic](https://langfuse.com/academy/monitoring)** (also called _online evaluation_) scores real requests in production. When live traffic surfaces failure modes your dataset missed, you add those examples to your dataset so future experiments catch them.

The AI Engineering Loop:

- [Trace](https://langfuse.com/academy/tracing): traces, sessions, agents, prompts
- [Monitor](https://langfuse.com/academy/monitoring): dashboards, LLM-as-judge, feedback
- [Build datasets](https://langfuse.com/academy/datasets): datasets, features-as-tests
- [Experiment](https://langfuse.com/academy/experiments): prompts, models, code variants
- [Evaluate](https://langfuse.com/academy/evaluate): judges, custom evals, annotation

In production, trace and monitor your application, and iterate directly on what monitoring surfaces. During development, build datasets, then experiment and evaluate, iterating until a change is good enough. Deploy it, and the loop starts again with new traces.

<a id="scores"></a>
## Scores

[Scores](scores/overview.md) are Langfuse's universal data object for storing evaluation results, whether from a human reviewer, an LLM judge, a deterministic check, or end-user feedback.

Every score has a **name**, a **value**, and a **data type** (`NUMERIC`, `CATEGORICAL`, `BOOLEAN`, or `TEXT`), and attaches to a trace, observation, session, or dataset run. See [score types](scores/overview.md#score-types), [how to create scores](scores/overview.md#how-to-create-scores), and [score analytics](scores/analytics.md).

<a id="evaluation-methods"></a>
## Evaluation methods

Evaluation methods produce [scores](#scores) automatically with a managed evaluator in Langfuse, manually in the UI, or programmatically from your own code:

| Method                                                                           | What it does                                                | Use when                                                                 |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------ |
| [LLM-as-a-Judge](evaluation-methods/llm-as-a-judge.md)             | Prompts an LLM to score outputs and explain its reasoning   | Subjective assessments at scale (tone, faithfulness, helpfulness)        |
| [Decision-model evaluators](evaluation-methods/decision-model-evaluators.md) | Asks typed questions and writes structured verdicts         | High-volume classification, rubric levels, or yes/no flags               |
| [Code evaluators](evaluation-methods/code-evaluators.md)           | Runs Python or TypeScript logic inside Langfuse             | Deterministic checks, schema validation, custom business rules           |
| [Annotation Queues](evaluation-methods/annotation-queues.md)       | Routes batches of items to reviewers with a shared schema   | Building ground truth, systematic labeling, calibration                  |
| [Scores via UI](evaluation-methods/scores-via-ui.md)               | Lets reviewers add scores directly on an item or experiment | Spot checks while inspecting individual traces or runs                   |
| [Scores via API/SDK](evaluation-methods/scores-via-api-sdk.md)         | Ingests scores computed in your application or pipeline     | End-user feedback, inline guardrails, external or custom eval frameworks |

<a id="evaluation-targets"></a>
## Evaluation targets

Langfuse has two evaluation targets: **[production traffic](#evaluating-production-traffic)** and **[experiments](#experiments)**. For both targets, you choose which **scope** to evaluate: a **trace** or an **observation**.

| Scope           | [Production traffic](#evaluating-production-traffic)                          | [Experiments](#experiments)                                                             |
| --------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **Trace**       | Score a whole request or agent run in live traffic                            | Score the end-to-end run for each [dataset](experiments/datasets.md) item |
| **Observation** | Score one step (LLM call, retrieval, or tool call) in live or historical data | Score an individual step within an experiment run                                       |

Managed evaluators ([LLM-as-a-Judge](evaluation-methods/llm-as-a-judge.md), [decision models](evaluation-methods/decision-model-evaluators.md), and [code evaluators](evaluation-methods/code-evaluators.md)) read the trace's [messages](../observability/features/messages.md) at trace scope, or one observation's input, output, metadata, and tool calls at observation scope. You pick the scope when testing an evaluator, and any [rule](#evaluators-and-rules) attached to it uses that scope.

<a id="evaluators-and-rules"></a>
## Evaluators and rules

Managed evaluators use the same evaluator-and-rule model for both [production traffic](#evaluating-production-traffic) and [experiments](#experiments), since both write to the same observations data model:

| Concept       | Role                                                                                                                                                                                                  |
| ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Evaluator** | Reusable scoring definition (prompt, typed questions, or code) with a score output and default variable mapping. Runs automatically via rules or on demand via [batch evaluation](#batch-evaluation). |
| **Rule**      | Filters and sampling rate that match incoming observations or traces and trigger one or more evaluators.                                                                                              |

How rules target each workflow:

- **Production traffic:** Filter incoming observations or traces (for example by observation type, name, environment, tags, or metadata) and set a sampling rate to control volume and cost.
- **Experiments:** Filter incoming observations from experiment runs (for example by dataset, experiment name, or an experiment item's root observation). Selecting managed evaluators on a dataset or experiment creates an observation rule scoped to that dataset at 100% sampling so new runs are scored automatically.

One rule can trigger multiple evaluators, and one evaluator can be reused across rules for both production traffic and experiments. When data shapes differ between rules, override the evaluator's default variable mapping on that rule assignment.

<a id="evaluating-production-traffic"></a>
## Evaluating production traffic

<span id="online-evaluation" />

To evaluate production traffic continuously, attach managed evaluators to a [rule](#evaluators-and-rules) that matches incoming observations or traces. Follow [Evaluate Production Traffic](get-started/evaluate-production-traffic.md) to create an evaluator and attach a rule in the UI. You can also score live traffic manually in the UI, route items to [annotation queues](evaluation-methods/annotation-queues.md), or push [scores via API/SDK](evaluation-methods/scores-via-api-sdk.md).

<a id="batch-evaluation"></a>
### Batch evaluation

<span id="backfill-evaluator-scores" />

Use batch evaluation to score a selected set of historical observations after they have been ingested. This is useful when you want to test a new or updated evaluator against existing production data or rerun failed evaluations.

1. Open the Tracing table.
2. Filter to the timeframe and observation criteria you want to evaluate.
3. Select the matching rows.
4. Click **Actions → Evaluate**.
5. Choose an evaluator and run it on the selected observations.

  ![Tracing table with filters applied before batch evaluation](../../assets/images/docs/llm-as-a-judge/observation-backfill.png)

The resulting scores are attached to the selected observations.

<a id="experiments"></a>
## Evaluating experiments

<span id="evaluating-experiments" />

An experiment runs your application against a [dataset](experiments/datasets.md) and evaluates the outputs. This is how you test changes before deploying to production. Follow [Evaluate Experiments](get-started/evaluate-experiments.md) to run your first experiment.

### Definitions

Before diving into experiments, it helps to understand the building blocks in Langfuse:

| Object                | Definition                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Dataset**           | A collection of test cases (dataset items). You can run experiments on a dataset.                                                                                                                                                                                                                                                                                                                                                                                                              |
| **Dataset item**      | One item in a dataset. Each dataset item contains an `input` (the scenario to test) and optionally an `expectedOutput`.                                                                                                                                                                                                                                                                                                                                                                        |
| **Task**              | The application code or prompt that you want to test in an experiment. It runs on each dataset item to produce an output.                                                                                                                                                                                                                                                                                                                                                                      |
| **Evaluation method** | A function that scores experiment results: a managed evaluator attached via a [rule](#evaluators-and-rules) ([LLM-as-a-Judge](evaluation-methods/llm-as-a-judge.md), [decision model](evaluation-methods/decision-model-evaluators.md), or [code evaluator](evaluation-methods/code-evaluators.md)), or a check run in your own code via [SDK](experiments/experiments-via-sdk.md) or [API](evaluation-methods/scores-via-api-sdk.md). |
| **Score**             | The output of an evaluation. See [Scores](#scores) for the available data types and details.                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Experiment run**    | A single execution of your task against all items in a dataset, producing traced outputs and scores.                                                                                                                                                                                                                                                                                                                                                                                           |

See the [experiments data model](experiments/data-model.md) for these objects.

### How these work together

When you run an experiment on a **dataset**, each **dataset item** is passed to the **task** you defined (for example, an LLM call, agent workflow, or prompt in your application). The task produces an output for each dataset item. This execution is an **experiment run**, and the resulting collection of outputs linked to dataset items are the **experiment results**.

To score these experiment results, [evaluation methods](#evaluation-methods) take in the dataset item and the output produced by the task, and produce [scores](#scores) based on criteria you define, either in your experiment runner via the SDK or automatically in Langfuse via [evaluators and rules](#evaluators-and-rules). Together, those scores show how your application performs across all test cases.

  ![Experiments flow](../../assets/images/docs/evaluation/experiments-flow.jpg)

You can [compare experiment runs](experiments/compare-experiments.md) to see whether a new prompt or application version improves scores, or identify specific inputs where your application struggles, before deploying to production. See the [experiments data model](experiments/data-model.md) for how these objects link together under the hood.

<a id="ways-to-run-experiments"></a>
### Ways to run experiments

| Path                                                                                        | Execution      | Data source                    | Use when                                                                                                                        |
| ------------------------------------------------------------------------------------------- | -------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| [Experiments via SDK](experiments/experiments-via-sdk.md)                     | Local or CI/CD | Langfuse dataset or local data | Testing full application or agent code in Python or JS/TS, including [CI gates](experiments/experiments-in-ci-cd.md) |
| [Experiments via OpenTelemetry](experiments/experiments-via-opentelemetry.md) | Local or CI/CD | Langfuse dataset or local data | Grouping OpenTelemetry spans into experiments from other languages or custom pipelines                                          |
| [Experiments via UI](experiments/experiments-via-ui.md)                       | Langfuse       | Langfuse dataset               | Iterating on [Prompt Management](../prompt-and-skill-management/prompts/overview.md) prompts and models without code                              |

<a id="monitor-evaluator-results"></a>
## Monitor evaluator results

Across both [production traffic](#evaluating-production-traffic) and [experiments](#experiments), track scores over time in [Score Analytics](scores/analytics.md) or [custom dashboards](../metrics/features/custom-dashboards.md), and compare runs in [Compare experiments](experiments/compare-experiments.md).

To get notified when scores or evaluator spend cross a threshold, open an evaluator and click **Add alert** (or click **Add alert** on the **Evaluators** page to watch combined evaluator spend):

- **Score threshold:** Defaults to the 1-day average for numeric and boolean outputs, or 1-day count for categorical outputs (for code evaluators, uses the first non-text score output).
- **Cost threshold:** Tracks spend for an individual LLM-as-a-Judge evaluator or across all evaluators.

Evaluator test runs are excluded automatically. See [Alerts](../observability/features/alerts.md#alert-setup) for notification channels and configuration.
