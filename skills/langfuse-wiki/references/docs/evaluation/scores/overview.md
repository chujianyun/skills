# Scores

Scores are Langfuse's universal data object for storing evaluation results. Any time you want to assign a quality judgment to an LLM output, whether by a [human annotation](../evaluation-methods/scores-via-ui.md), an [LLM judge](../evaluation-methods/llm-as-a-judge.md), a [programmatic check](../evaluation-methods/scores-via-api-sdk.md), or end-user feedback, the result is stored as a score.

Every score has a **name** (like `"correctness"` or `"helpfulness"`), a **value**, and a **[data type](#score-types)**. Scores also support an optional **[comment](#score-comments)** for additional context.

Scores can be attached to [traces](../../observability/concepts.md#observations-and-traces), [observations](../../observability/concepts.md#observations-and-traces), [sessions](../../observability/concepts.md#sessions), or [dataset runs](../experiments/data-model.md). Most commonly, scores are attached to traces to evaluate a single end-to-end interaction.

Once you have scores, they show up in [score analytics](analytics.md), can be visualized in [custom dashboards](../../metrics/features/custom-dashboards.md), and can be queried via the [API](../../api-and-data-platform/features/public-api.md).

<a id="when-to-use-scores"></a>
## When to Use Scores

Scores become useful when you want to go beyond observing what your application does and start measuring how well it does it. Common use cases:

- **Collecting user feedback**: Capture thumbs up/down or star ratings from your users and attach them to traces. See the [user feedback guide](../../observability/features/user-feedback.md).
- **Evaluating production traffic**: Set up automated evaluators (like [LLM-as-a-Judge](../evaluation-methods/llm-as-a-judge.md)) to continuously score production traces for things like hallucination, relevance, or tone.
- **Running guardrails**: Score whether outputs pass safety checks like PII detection, format validation, or content policy compliance.
- **Evaluating experiments**: When you change a prompt, model, or pipeline, run an [experiment](../experiments/datasets.md) to score the new version against a dataset.

<a id="score-types"></a>
## Score Types

Langfuse supports four score data types:

| Type          | Value                                                                       | Use when                                                                                                                                                                                                                                                |
| ------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `NUMERIC`     | Float (e.g. `0.9`)                                                          | Continuous judgments like accuracy, relevance, or similarity scores                                                                                                                                                                                     |
| `CATEGORICAL` | String from predefined categories (e.g. `"correct"`, `"partially correct"`) | Discrete classifications where the set of possible values is known upfront                                                                                                                                                                              |
| `BOOLEAN`     | `0` or `1`                                                                  | Pass/fail checks like hallucination detection or format validation                                                                                                                                                                                      |
| `TEXT`        | Free-form string (1-500 characters)                                         | Open-ended annotations like reviewer notes or qualitative feedback. Often used for [open coding](https://en.wikipedia.org/wiki/Open_coding) before formalizing into quantifiable scores via [axial coding](https://en.wikipedia.org/wiki/Axial_coding). |

Text scores are designed for qualitative, open-ended scoring. Because free-form text cannot be meaningfully aggregated or compared, text scores are not supported in [experiments](../concepts.md#experiments), [LLM-as-a-Judge](../evaluation-methods/llm-as-a-judge.md), or [score analytics](analytics.md).

_[Video: Add boolean and text scores](https://static.langfuse.com/docs-videos/score-types.mp4): Observation of a support reply. Click “Annotate”, then “Add score” and pick Cites Help Article (Boolean); click False. Add Reviewer Notes (Text) and type a note. Both scores are listed on the observation's Scores tab._

<a id="how-to-create-scores"></a>
## How to Create Scores

There are five ways to add scores:

- **LLM-as-a-Judge**: Set up [automated evaluators](../evaluation-methods/llm-as-a-judge.md) that score traces based on custom criteria (e.g. hallucination, tone, relevance). These can return numeric or categorical scores plus reasoning, and can evaluate production traffic or experiments.
- **Code evaluators**: Run [custom Python or TypeScript evaluators](../evaluation-methods/code-evaluators.md) in Langfuse for deterministic checks such as exact match, JSON validation, or custom business rules.
- **Scores via UI**: Team members [manually score](../evaluation-methods/scores-via-ui.md) traces, observations, or sessions directly in the Langfuse UI. Requires a [score config](https://langfuse.com/faq/all/manage-score-configs) to be set up first.
- **Annotation Queues**: Set up [structured review workflows](../evaluation-methods/annotation-queues.md) where reviewers work through batches of traces.
- **Scores via API/SDK**: [Programmatically add scores](../evaluation-methods/scores-via-api-sdk.md) from your application code. This is the way to go for user feedback (thumbs up/down, star ratings), guardrail results, or custom evaluation pipelines.

<a id="scores-vs-tags"></a>
## Should I Use Scores or Tags?

|                | Scores                                                               | Tags                                                |
| -------------- | -------------------------------------------------------------------- | --------------------------------------------------- |
| **Purpose**    | Measure _how good_ something is                                      | Describe _what_ something is                        |
| **Data**       | Numeric, categorical, boolean, or text value                         | Simple string label                                 |
| **When added** | Can be added at any time, including long after the trace was created | Set during tracing and cannot be changed afterwards |
| **Used for**   | Quality measurement, analytics, experiments                          | Filtering, segmentation, organizing                 |

As a rule of thumb: if you already know the category at tracing time (e.g. which feature or API endpoint triggered the trace), use a [tag](../../observability/features/tags.md). If you need to classify or evaluate traces later, use a score.

<a id="score-comments"></a>
## Score Comments

Every score supports an optional **comment** field. Use it to capture reasoning (e.g. why an LLM judge assigned a particular score), reviewer notes, or context that helps others understand the score value. Comments are shown alongside scores in the Langfuse UI.

Use a [`TEXT` score](#score-types) instead of comments to capture standalone qualitative feedback -- comments are best for additional reasoning on an existing score.
