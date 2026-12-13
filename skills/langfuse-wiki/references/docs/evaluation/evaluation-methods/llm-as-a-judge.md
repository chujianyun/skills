# LLM-as-a-Judge

LLM-as-a-Judge is an evaluation methodology where an LLM is used to assess the quality of outputs produced by another LLM application. Instead of relying solely on human reviewers or simple heuristic metrics, you prompt a capable model (the "judge") to score and reason about application outputs against defined criteria.

This approach has become one of the most popular methods for evaluating LLM applications because it combines the nuance of human judgment with the scalability of automated evaluation.

To evaluate production traffic with an evaluator and a rule, start with [Evaluate Production Traffic](../get-started/evaluate-production-traffic.md). To see what this evaluator can run against, read more on [evaluation targets](../concepts.md#evaluation-targets).

_[Video: Set up an LLM-as-a-judge evaluator](https://static.langfuse.com/docs-videos/2026-08-21-evaluator-llmaaj-setup.mp4): Evaluators > “New evaluator” > template “Classify Input Topic” (LLM-as-a-judge). Filter the sample observations to the support chatbot, map the {{input}} variable to payload.message under “Map variables to data”, run the judge on one sample to see its score and reasoning, then click “Create evaluator” and confirm the rule in the “Evaluator saved” dialog._

<a id="how-llm-as-a-judge-works"></a>
## How LLM-as-a-Judge works

The core idea is straightforward: present an LLM with the input, the application's output, and a scoring rubric, then ask it to evaluate the output. The judge model produces a [`score`](../scores/overview.md) along with reasoning explaining its assessment.

A typical LLM-as-a-Judge prompt includes:

1. **Evaluation criteria** — a rubric defining what "good" looks like (e.g., "Score 1 if the answer is factually incorrect, 5 if fully accurate and well-sourced")
2. **Input context** — the original user query or prompt
3. **Output to evaluate** — the application's response
4. **Optional reference** — ground truth or expected output for comparison

The judge model then returns a structured score and reasoning that can be tracked, aggregated, and analyzed over time. In Langfuse, that score can be numeric, categorical, or boolean. Use numeric scores for continuous judgments like helpfulness from `0` to `1`. Use categorical scores when you want explicit labels such as `correct`, `partially_correct`, or `incorrect`. Use boolean scores for binary decisions where the outcome is `true` or `false`, such as whether a user is disagreeing with the assistant, whether a request is out-of-scope, or whether an answer violates policy. For more production-monitoring examples, see [LLM-as-a-Judge for Production Monitoring](https://langfuse.com/blog/2026-04-01-llm-as-a-judge-production-monitoring).

## Why use LLM-as-a-Judge?

- **Scalable:** Judge thousands of outputs quickly versus human annotators.
- **Human‑like:** Captures nuance (e.g. helpfulness, toxicity, relevance) better than simple metrics, especially when rubric‑guided.
- **Repeatable:** With a fixed rubric, you can rerun the same prompts to get consistent scores.

A judge is a prompt you wrote, so check that it scores cases the way your reviewers would before you rely on it: [calibrate it against labeled examples](https://langfuse.com/guides/llm-as-a-judge-calibration-skill), or compare its scores with human annotation scores on the same data in [Score Analytics](../scores/analytics.md#human-vs-ai-annotation-agreement).

<a id="set-up-step-by-step"></a>
## Set up step-by-step

### Set up an LLM connection

<span id="project-default-model" />

To use an LLM-as-a-Judge evaluator, you need an [LLM connection](../../administration/llm-connections.md). Evaluators use the project default model unless you select a dedicated model for an evaluator. When you update the project default model, every evaluator that uses it runs with the new model.

### Create an LLM-as-a-Judge evaluator

Go to the Evaluators page and click **New evaluator**. Under **Start from scratch**, choose **LLM-as-a-judge** to start with a blank prompt, or select a template provided by Langfuse. A template prepopulates a new evaluator that you can edit without changing the original.

  ![Evaluators page with the New evaluator button](../../../assets/images/docs/evaluation/create-evaluator.png)

### Define the evaluator

An evaluator defines how data is scored: its [judge prompt](https://langfuse.com/academy/evaluate/writing-evaluators#writing-a-good-llm-as-a-judge), model, score definition, and default variable mappings. [Rules](../concepts.md#evaluators-and-rules) select the incoming observations or traces on which it runs.

1. Select the model to use: the project default model or a dedicated model for this evaluator.
2. Write or edit the evaluation prompt with `{{variables}}` for the data the judge needs, such as `{{input}}`, `{{output}}`, or `{{ground_truth}}`. See [Judge prompt](#judge-prompt) for prompt roles and media.
3. Choose a [score type](../scores/overview.md#score-types): Numeric for values such as helpfulness from `0` to `1`, Categorical for labels, or Boolean for `true` / `false` decisions. For Categorical scores, define the allowed categories. You can allow multiple matches when more than one category may apply.

<a id="choose-the-scope"></a>
### Choose the scope

<span id="observation-evaluator-context" />

On the right, under **Evaluate**, choose whether the evaluator scores single observations or whole traces, then filter to representative samples.

**Observations**

Filter observations by type, name, metadata, or trace attributes such as tags. An observation evaluator sees only the matched observation, not its sibling or child observations. To score a whole trace, choose **Traces**, or filter on **Is Root Observation** and record the trace's overall input and output on the root observation.

**Traces**

Filter traces by trace attributes such as trace name, user ID, session ID, or tags, or by observation attributes such as name, type, model, or metadata. Langfuse checks the filters against each observation in the trace. A trace matches if at least one observation matches all filters, so **Name** `= guardrail` with **Provided Model Name** `= gpt-5` matches only traces whose guardrail step itself used `gpt-5`.

A trace evaluator reads the trace's [messages](../../observability/features/messages.md), not only the observation that matched. An observation rule scores each matching observation, while a trace rule scores the whole trace once it stops receiving observations, however many of its observations match.

### Map variables

Map each prompt variable by clicking the data you want to use.

**Observations**

Select an observation's input, output, metadata, or tool calls. If you plan to use the evaluator in prompt experiments, also map **Expected Output** and **Experiment Item Metadata**.

**Traces**

Map each variable to the trace's messages. A blank evaluator starts with a `{{messages}}` variable that already reads them. If the trace has several threads, see [Multi-threaded agents](#multi-threaded-agents).

### Test the evaluator

<span id="test-evaluator" />

Select a sample and run the evaluator. Inspect the score and reasoning, then iterate on the model, prompt, score definition, or mappings until the result is useful.

**Observations**

  ![Testing an LLM-as-a-Judge evaluator with sample observations](../../../assets/images/docs/evaluation/test-llm-evaluator.png)

**Traces**

The sample shows the trace's messages, the same data the evaluator reads. A trace without messages shows **This trace cannot be evaluated**; see [Why does my trace have no messages?](https://langfuse.com/faq/all/trace-has-no-messages)

### Save the evaluator

After saving, you can:

- Create a [rule](../concepts.md#evaluators-and-rules) from the filters you used to select test samples, or attach the evaluator to an existing rule to run it on incoming observations or traces. The rule uses the scope you tested with, and the scope is fixed after creation.
- Continue without a rule. Observation evaluators also work in [batch evaluation](../concepts.md#batch-evaluation) and [prompt experiments](../experiments/experiments-via-ui.md).

✨ Done! You have created an evaluator, tested it on sample data, and can run it on production traffic with a rule.

  Need deterministic custom logic? Use [code
  evaluators](code-evaluators.md) or
  ingest scores from an [external evaluation
  pipeline](scores-via-api-sdk.md). Need a
  typed verdict (label, rubric level, or yes/no)? Use a [decision-model
  evaluator](decision-model-evaluators.md).

<a id="deep-dive"></a>
## Deep dive

<a id="judge-prompt"></a>
### Judge prompt

<a id="prompt-roles"></a>
#### Prompt roles

<span id="prompt-message-roles" />

A judge prompt is a sequence of turns, each with a role, that Langfuse sends to the LLM-as-a-Judge model in order. The turns belong to the evaluator itself; data from the scored observation or trace reaches the judge only through mapped `{{variables}}`. You do not need every role; a single **User** turn is enough for a simple evaluator.

| Role          | When to use it                                                                                                                   | Example                                                                 |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| **System**    | Set stable evaluator instructions, its rubric, and constraints that apply to every case. A **System** turn must come first.      | `You are a strict evaluator. Check whether the answer is grounded.`     |
| **User**      | Provide the evaluation task and changing data through mapped variables.                                                          | `Evaluate {{output}} against {{ground_truth}}.`                         |
| **Assistant** | Add a few-shot example of how the LLM-as-a-Judge evaluator should respond, or an earlier reply before a follow-up **User** turn. | `The answer is not grounded because it contradicts the reference text.` |

<a id="multi-modal-evaluation"></a>
#### Multi-modal evaluation

LLM-as-a-Judge evaluators can score observations that contain images, audio, documents, and other media. Add a variable such as `{{input}}` or `{{output}}` to the evaluator prompt, then map it to an observation field that contains [Langfuse media](../../observability/features/multi-modality.md). Langfuse resolves the media reference and sends the attachment to the LLM-as-a-Judge model together with the surrounding text.

For example, use multi-modal evaluators to:

- Compare an image description with the source image.
- Evaluate a voice agent response against the original audio.
- Check whether an answer is grounded in an attached PDF.

The selected LLM-as-a-Judge model and provider must support the media type. Langfuse returns an evaluator error if the media cannot be sent to that model. Self-hosters can configure media delivery and attachment size limits with the [`LANGFUSE_EVALUATOR_MEDIA_*` environment variables](https://langfuse.com/self-hosting/configuration#llm-as-a-judge-media).

<a id="multi-threaded-agents"></a>
### Multi-threaded agents

Observation evaluators work the same in single-threaded and multi-threaded applications. Each one scores a single step within the trace, such as one sub-agent's LLM call, so you set it up the same way however complex the agent is. Trace evaluators read every thread in the trace, in the order the threads started, so the first thread can be a guardrail or sub-agent rather than the main agent's thread.

A trace variable reads the first thread by default. To evaluate another thread, open the variable's mapping and choose an entry under **Threads**:

- `[0]`, `[1]`, `[2]`, and so on: one thread, counted from `[0]` in the order the threads started.
- `[*]`: every thread.
- `last`: the last thread.

This `trip-planner` trace has three threads:

  ![LLM-as-a-Judge Map variables step with the Threads list expanded. The entries [0], [1], and [2] point to threads 1.1, 1.2, and 1.3 of a trip-planner trace.](../../../assets/images/docs/evaluation/llm-as-a-judge-multi-thread-mapping.png)

- **`[0]` is thread 1.1**, a guardrail call that checks the user's request and returns `{"intent": "plan_trip", "budget_usd": 2000}`.
- **`[1]` is thread 1.2**, the main agent's work. It calls tools such as `search_activities`, `loadSkill`, and `get_restaurants`, then answers.
- **`[2]` is thread 1.3**, a sub-agent that the main agent spawned to draft the day-by-day itinerary.

The default mapping, `$[0].messages`, scores the guardrail call. To score the main agent's answer instead, expand `[1]` and press **Use** on `messages`, which maps the variable to `$[1].messages`.

The trace preview first shows only the top-level threads. Thread 1.3 is nested under the main agent, so the preview hides it behind **1 nested thread hidden** until you click **Show**. The evaluator still reads it as `[2]`.

  ![Trace preview with 1 nested thread hidden above threads 1.1 and 1.2](../../../assets/images/docs/evaluation/llm-as-a-judge-nested-thread-hidden.png)

See [Multi-threaded applications](../../observability/features/messages.md#multi-threaded) for how threads are built.

<a id="where-evaluators-run"></a>
### Where evaluators run

LLM-as-a-Judge evaluators are executed by the Langfuse **worker**: it picks up each matching observation or trace from a queue, renders the evaluation prompt, calls the model through the project's [LLM connection](../../administration/llm-connections.md), and writes the resulting score back. Nothing runs inside your application or in the browser.

For self-hosted deployments this means the worker container — not the web container and not your instrumented application — needs network egress to the LLM provider or gateway configured in the LLM connection, and the [SSRF allowlist variables](../../administration/llm-connections.md#blocked-ip-address) apply to that call. Scale the LLM-as-a-Judge execution queue with `LANGFUSE_LLM_AS_JUDGE_EXECUTION_WORKER_CONCURRENCY` (default `5`); the legacy evaluation queue uses `LANGFUSE_EVAL_EXECUTION_WORKER_CONCURRENCY`. On Langfuse Cloud, evaluators run in Langfuse's infrastructure. [Code evaluators](code-evaluators.md) use a separate worker queue and sandbox.

<a id="api"></a>
### Programmatic setup via API and MCP

Beyond the UI, you can set up and manage LLM-as-a-Judge evaluation programmatically through the public API. This is useful for version-controlling your evaluation setup, replicating it across projects, or automating rollouts from a deployment pipeline.

The setup is split into two resources:

- **Evaluators** define _how_ to score data: the judge prompt, its `{{variables}}`, default variable mappings, the structured output definition (numeric, boolean, or categorical), and the optional model configuration. Each evaluator has a stable ID. Updating its definition creates a new version, and active rules automatically use the latest version.
- **Evaluation rules** define _which_ live observations or traces are evaluated: filters, sampling rate, and one or more evaluator assignments. An assignment can use the evaluator's default mapping or override it for that rule. The `tool_calls` mapping source is available for observation data.

A typical flow is to create an evaluator, read back its stable ID, variables, and output definition, then create a rule and attach one or more evaluators to it.

The endpoints are designed to be explored and consumed by coding agents. The recommended way to set up evaluators programmatically is to point an agent at the API reference and have it create the evaluators and wire up the evaluation rules for you.

Observation evaluation rules support a boolean `isRootObservation` filter with the `=` and `<>` operators. To target logical roots, include this filter in the rule:

```json
{
  "type": "boolean",
  "column": "isRootObservation",
  "operator": "=",
  "value": true
}
```

To score whole traces, create the rule with `target` set to `trace`. The target defaults to `observation` and can't be changed later. Every variable on a trace rule must read `threads`, the trace messages, through the evaluator's default mapping or the rule's assignment. Langfuse doesn't fill in this mapping.

```json
{
  "name": "Task completion",
  "target": "trace",
  "enabled": true,
  "filter": [
    {
      "type": "stringOptions",
      "column": "traceName",
      "operator": "any of",
      "value": ["support-agent"]
    }
  ],
  "evaluatorAssignments": [
    {
      "evaluatorId": "<evaluator-id>",
      "variableMapping": [
        { "variable": "messages", "source": "threads", "jsonPath": "$[0].messages" }
      ]
    }
  ]
}
```

`$[0].messages` reads the first thread, like the default in the UI; see [Multi-threaded agents](#multi-threaded-agents). For the last thread, use `$[-1:].messages`, because negative indices such as `$[-1]` are rejected. Trace rules accept fewer filter columns and operators than observation rules.

See the stable [Evaluators](https://api.reference.langfuse.com/#tag/evaluators) and [Evaluation Rules](https://api.reference.langfuse.com/#tag/evaluationrules) API reference for the full request and response schemas.

The [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md) uses the same `target` and `threads` names in its evaluator and rule tools. To test an evaluator on a whole trace, call `testEvaluator` without an `observationId`.

## Advanced topics

### Advanced score configuration

In Advanced, use the score description and score reasoning fields to give the model more detail about the structured output it should return. This helps the judge return the intended score and explanation.

### Backfill historical observation scores

Use [batch evaluation](../concepts.md#batch-evaluation) to run an LLM-as-a-Judge evaluator on selected historical observations.

## Debug LLM-as-a-Judge executions

<span id="trace-evaluator-executions" />

Every LLM-as-a-Judge evaluator execution creates a full trace, giving you complete visibility into the evaluation process. This allows you to debug prompt issues, inspect model responses, monitor token usage, and trace evaluation history.

You can show the LLM-as-a-Judge execution traces by filtering for the environment `langfuse-llm-as-a-judge` in the tracing table:

  ![Tracing table filtered to langfuse-llm-as-a-judge
  environment](https://langfuse.com/images/docs/evaluation/llm-as-a-judge-debug-traces.png)

**LLM-as-a-Judge Execution Status**

- **Completed**: Evaluation finished successfully.
- **Error**: Evaluation failed and will not be retried automatically (click execution trace ID for details).
- **Delayed**: Evaluation encountered a retryable provider error, such as a rate limit, and is waiting for a scheduled retry. See [retry timing](#rate-limits-and-retries).
- **Pending**: Evaluation is queued and waiting to run.

### Evaluator not running

<span id="troubleshooting-observation-level-evaluators" />

If an evaluator produces no scores, see [Why is my observation-level evaluator not executing?](https://langfuse.com/faq/all/observation-eval-not-executing) or [Why is my trace evaluator not running?](https://langfuse.com/faq/all/trace-evaluation-not-running) for common causes and solutions.

<a id="model-configuration-not-valid"></a>
### "Model configuration not valid for evaluation"

When you save an LLM-as-a-Judge evaluator, Langfuse sends one short test request to the selected model using the evaluator's structured output definition (the score type you chose). If that request fails, saving is blocked with `Model configuration not valid for evaluation.` followed by the error the provider returned. Typical causes:

- The model or the proxy in front of it does not support structured outputs (JSON schema). Provider errors that mention `response_format` usually point to this. Choose a model that supports structured output, or route to the provider directly instead of through a proxy that strips the parameter.
- The model name does not exist at the provider, or the API key or base URL of the [LLM Connection](../../administration/llm-connections.md) is wrong. The provider's error text names the exact problem.

Fix the connection or pick a different model, then save again. The same check runs when you change the model of an existing evaluator.

<a id="rate-limits-and-retries"></a>
### Rate limits and retries

When the judge's LLM provider returns a retryable error, such as a rate-limit HTTP `429` from Azure OpenAI, Langfuse schedules another attempt on the worker queue. By default, it allows **up to four queued retries in addition to the initial attempt**, spread across a **120-minute retry window**. Each attempt sends at most one request to the provider.

The nominal retry targets are approximately **5, 43, 82, and 120 minutes** into that window. These are elapsed times, not delays to add after each failure. The targets are evenly spaced after the first five-minute target; the queue does not use exponential backoff for this schedule. Each scheduled delay has up to **±20% jitter**, capped at the remaining time in the window.

A rate-limit `429` also pauses that model on the LLM connection for every evaluation that uses it, for as long as the provider's `retry-after` header asks (between 5 seconds and 5 minutes, 60 seconds if the header is missing). An attempt during the pause fails without calling the provider and counts toward the retry limit. A retry after a rate limit runs no earlier than the end of the pause, even if its scheduled target is sooner.

The retry window starts at the evaluation job's creation time plus its configured initial evaluation delay. Queue wait time consumes that window, so these times are approximate and fewer than four retries may be scheduled. A queued retry can execute after the window ends. After a failed attempt, Langfuse sets the execution to **Error** if the retry count or time budget is exhausted. Permanent credential, billing, or model errors do not follow this schedule and can pause the evaluator; a `429` with `insufficient_quota` is one such terminal error.

Self-hosters can change the retry count with `LANGFUSE_LLM_AS_JUDGE_QUEUE_RETRY_MAX_ATTEMPTS` and the window with `LANGFUSE_LLM_AS_JUDGE_QUEUE_RETRY_MAX_AGE_SECONDS` on the worker. See [retry configuration](https://langfuse.com/self-hosting/configuration#llm-as-a-judge-retries) for defaults and units. These are deployment settings, not per-project controls in Langfuse Cloud.

Langfuse does not provide a requests-per-minute limit or a time-of-day execution schedule for managed evaluators. Use [rule filters and sampling](../concepts.md#evaluators-and-rules) to reduce the volume evaluated. Self-hosted worker concurrency controls simultaneous executions; it does not enforce a per-minute rate.

<a id="rerun-failed-evaluations"></a>
### Find and rerun failed evaluations

1. On the **Evaluators** page, open the evaluator's actions menu and choose **View executions**. You can also filter the Traces table to the environment `langfuse-llm-as-a-judge`. Adjust the time range to include the failed attempts.
2. Inspect executions with errors and open their traces to read the provider error and rendered prompt. A failed attempt may still have a scheduled retry; check whether the evaluation is **Delayed** or has reached terminal **Error** before rerunning it.
3. Identify the original application data from the execution trace's `target_trace_id` and, for observation-level evaluation, `target_observation_id` metadata. Resolve the provider quota or configuration problem first.
4. Open the evaluator and check for a blocked status or banner. After fixing the provider problem, **reactivate** the evaluator if it was paused so it can resume evaluating production traffic. See [LLM connection troubleshooting](https://langfuse.com/faq/all/observation-eval-not-executing#llm-connection).
5. Return to the original application traces in the Traces table, select the affected rows, and choose **Actions → Evaluate**. Select the evaluator to run a new [batch evaluation](../concepts.md#batch-evaluation) on those observations. For a broader historical backfill, use [Also run on past observations](../concepts.md#backfill-evaluator-scores).

Rerun the original application data, rather than the judge's execution traces. Batch evaluation creates new evaluations and can also score observations that already have scores; select the affected data carefully.

## FAQ

### What is LLM-as-a-Judge evaluation?

LLM-as-a-Judge is an evaluation methodology where a large language model (the "judge") assesses the quality of outputs from another LLM application. The judge model is given the input, the application's output, and a scoring rubric, then produces a score with reasoning. It's one of the most popular approaches for evaluating LLM applications because it combines human-like nuance with automated scalability.

### How accurate is LLM-as-a-Judge compared to human evaluation?

Research shows that strong LLM judges (such as GPT-5 class models) achieve 80-90% agreement with human evaluators on many quality dimensions, which is comparable to inter-annotator agreement between humans. Accuracy improves significantly with well-designed rubrics and clear evaluation criteria. For best results, [calibrate your LLM-as-a-Judge setup](https://langfuse.com/guides/llm-as-a-judge-calibration-skill) against a small set of human-annotated examples, and use [Score Analytics](../scores/analytics.md#human-vs-ai-annotation-agreement) to measure agreement between judge and human scores.

### What models work best as LLM judges?

The most capable models generally produce the best evaluations. Models with strong instruction-following and reasoning capabilities (such as GPT-4o, Claude Sonnet, or Gemini Pro) are commonly used. The judge model should support structured output so scores can be reliably parsed. In Langfuse, you configure the judge model via [LLM Connections](../../administration/llm-connections.md).

### How much does LLM-as-a-Judge cost?

Cost depends on the judge model and the size of the inputs being evaluated. A typical evaluation costs $0.01-0.10 per assessment. You can manage costs by: (1) using sampling to evaluate a percentage of traces, (2) targeting specific observations instead of full traces, and (3) choosing cost-effective judge models for simpler evaluations.

### Can I use LLM-as-a-Judge for RAG evaluation?

Yes. LLM-as-a-Judge is particularly effective for RAG pipelines. You can evaluate faithfulness (is the answer grounded in the retrieved context?), relevance (does the answer address the question?), and completeness (does the answer cover all relevant information?). Langfuse also integrates with [RAGAS](https://langfuse.com/resources/engineering/evaluation-of-rag-with-ragas) for specialized RAG evaluation metrics.

[Ask another question](../../ask-ai.md)

## Related resources

- [Langfuse Academy: Evaluation](https://langfuse.com/academy/evaluate) covers how LLM-as-a-judge fits with manual review and code evaluators.
- [Writing good evaluators](https://langfuse.com/academy/evaluate/writing-evaluators) explains how to design judge prompts you can trust.
- [Choosing what to evaluate](https://langfuse.com/academy/evaluate/choosing-what-to-evaluate) helps you decide which quality checks are worth automating.
- [Calibrate your LLM-as-a-judge](https://langfuse.com/guides/llm-as-a-judge-calibration-skill) to check whether your judge agrees with how you would label cases.
- [Score Analytics](../scores/analytics.md#human-vs-ai-annotation-agreement) measures agreement between judge scores and human annotation scores, for example with Cohen's Kappa and a confusion matrix.
