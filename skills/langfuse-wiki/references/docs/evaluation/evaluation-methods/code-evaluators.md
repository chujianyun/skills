# Code evaluators

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Available |

  **Self-hosted:** Code evaluators require a configured [code evaluator
  dispatcher](https://langfuse.com/self-hosting/configuration/code-evaluators). They are disabled
  when no dispatcher is set. To run evaluator code on your own sandboxed
  executor instead of AWS Lambda, see [External HTTP
  dispatcher](https://langfuse.com/self-hosting/configuration/code-evaluators#external-dispatcher).

  Code evaluators require observations ingested with an OpenTelemetry-based SDK:
  Python SDK v3+ or JS/TS SDK v4+. If needed, see the [Python v2 → v3 migration
  guide](../../observability/sdks/upgrade-path/python-v2-to-v3.md) or [JS/TS v3 →
  v4 migration guide](../../observability/sdks/upgrade-path/js-ts-v3-to-v4.md).

Code evaluators run custom Python or TypeScript logic in Langfuse and return one or more [scores](../scores/overview.md). Use them for deterministic, objective checks where code is more reliable than a model-based judgment.

Common examples include exact match checks, regex validation, JSON parseability, schema validation, keyword checks, tool-call checks, and custom business rules.

Use [LLM-as-a-Judge](llm-as-a-judge.md) instead when the evaluation needs semantic judgment, rubric-based reasoning, or subjective assessment such as helpfulness, tone, or answer quality.

To evaluate production traffic with an evaluator and a rule, start with [Evaluate Production Traffic](../get-started/evaluate-production-traffic.md). To see what this evaluator can run against, read more on [evaluation targets](../concepts.md#evaluation-targets).

_[Video: Set up a code evaluator](https://static.langfuse.com/docs-videos/2026-08-21-evaluator-code-setup.mp4): Evaluators > “New evaluator” > browse templates, search for and pick “Detect User Frustration (ALL CAPS)” (TypeScript code evaluator). In “Test with sample observations”, filter to the support chatbot's generations, select one and click “Run test on this sample” to see the score and comment. “Create evaluator” at the bottom right saves it._

<a id="set-up-step-by-step"></a>
## Set up step-by-step

### Create a code evaluator

Go to the Evaluators page and click **New evaluator**. Under **Start from scratch**, choose **Code**, then select Python or TypeScript.

  ![Evaluators page with the New evaluator button](../../../assets/images/docs/evaluation/create-evaluator.png)

### Write the evaluate function

<span id="define-and-test-the-evaluator" />

The evaluator definition contains the language and `evaluate` function that Langfuse runs. [Rules](../concepts.md#evaluators-and-rules) select the incoming observations or traces on which it runs.

Implement the `evaluate` function and return one or more [scores](#score-fields). Keep the code deterministic and within the [runtime constraints](#runtime-constraints).

<a id="choose-the-scope"></a>
### Choose the scope

On the right, under **Evaluate**, choose whether the evaluator scores single observations or whole traces, then filter to representative samples.

**Observations**

Filter observations by type, name, metadata, or trace attributes such as tags. An observation evaluator sees only the matched observation, not its sibling or child observations. To score a whole trace, choose **Traces**, or filter on **Is Root Observation** and record the trace's overall input and output on the root observation.

**Traces**

Filter traces by trace attributes such as trace name, user ID, session ID, or tags, or by observation attributes such as name, type, model, or metadata. Langfuse checks the filters against each observation in the trace. A trace matches if at least one observation matches all filters, so **Name** `= guardrail` with **Provided Model Name** `= gpt-5` matches only traces whose guardrail step itself used `gpt-5`.

A trace evaluator reads the trace's [messages](../../observability/features/messages.md), not only the observation that matched. An observation rule scores each matching observation, while a trace rule scores the whole trace once it stops receiving observations, however many of its observations match.

### Read data from `ctx`

Unlike LLM-as-a-Judge, code evaluators do not have a separate variable-mapping step. Your code reads the data it needs directly from `ctx`.

**Observations**

Read the observation's input, output, metadata, and tool calls from `ctx.observation`. In experiments, `ctx.experiment` also holds the item's expected output and metadata. See [Observation context](#observation-context).

**Traces**

Read the trace's messages from `ctx.trace.threads[0].messages`. In TypeScript, type the function as `evaluate(ctx: EvaluationContext<"trace">)`. If the trace has several threads, see [Multi-threaded agents](#multi-threaded-agents). See [Trace context](#trace-context).

To score observations and traces with the same evaluator, branch on the target type. See [Observations and traces in one evaluator](#observations-and-traces).

### Test the evaluator

Select a sample and run the evaluator. Use the test result to confirm that the data passed to `ctx` matches what your code expects.

**Observations**

  ![Testing a code evaluator with sample observations](../../../assets/images/docs/evaluation/test-code-evaluator.png)

**Traces**

The sample shows the trace's messages, the same data the evaluator reads. A trace without messages shows **This trace cannot be evaluated**; see [Why does my trace have no messages?](https://langfuse.com/faq/all/trace-has-no-messages)

### Save the evaluator

After saving, you can:

- Create a [rule](../concepts.md#evaluators-and-rules) from the filters you used to select test samples, or attach the evaluator to an existing rule to run it on incoming observations or traces. The rule uses the scope you tested with, and the scope is fixed after creation.
- Continue without a rule. Observation evaluators also work in [batch evaluation](../concepts.md#batch-evaluation) and [prompt experiments](../experiments/experiments-via-ui.md).

<a id="function-contract"></a>
## Function contract

Each evaluator exposes an `evaluate` function. Langfuse passes an `EvaluationContext` and expects an `EvaluationResult` with one or more scores.

<a id="observation-context"></a>
### Observation context

<span id="context-fields" />

Observation and experiment evaluators receive the matched observation and, in experiments, the dataset item.

**Python**

```python
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolCall:
    id: str = ""
    name: str = ""
    arguments: Any = None
    type: str = ""
    index: int = 0


@dataclass
class ObservationContext:
    input: Any = None
    output: Any = None
    metadata: Any = None
    tool_calls: list[ToolCall] = field(default_factory=list)


@dataclass
class ExperimentContext:
    item_expected_output: Any = None
    item_metadata: Any = None


@dataclass
class EvaluationContext:
    observation: ObservationContext
    experiment: ExperimentContext | None = None


@dataclass
class Score:
    value: int | float | str | bool
    name: str
    data_type: str | None = None
    comment: str | None = None
    config_id: str | None = None
    metadata: dict[str, Any] | None = None


@dataclass
class EvaluationResult:
    scores: list[Score]


def evaluate(ctx: EvaluationContext) -> EvaluationResult:
    output_present = ctx.observation.output is not None

    return EvaluationResult(
        scores=[
            Score(
                name="Output present",
                value=output_present,
                data_type="BOOLEAN",
                comment=(
                    "Observation output is present."
                    if output_present
                    else "Observation output is missing."
                ),
                metadata={"rule": "output_present"},
            )
        ]
    )
```

**TypeScript**

```ts
type ToolCall = {
  id: string;
  name: string;
  arguments: unknown;
  type: string;
  index: number;
};

type EvaluationContext = {
  observation: {
    input: any;
    output: any;
    metadata: any;
    toolCalls: ToolCall[];
  };
  experiment:
    | {
        itemExpectedOutput: any;
        itemMetadata: any;
      }
    | undefined;
};

type ScoreBase = {
  name: string;
  comment?: string;
  configId?: string | null;
  metadata?: Record<string, unknown>;
};

type NumericScore = ScoreBase & { dataType: "NUMERIC"; value: number };
type BooleanScore = ScoreBase & { dataType: "BOOLEAN"; value: boolean };
type CategoricalScore = ScoreBase & { dataType: "CATEGORICAL"; value: string };
type TextScore = ScoreBase & { dataType: "TEXT"; value: string };

type Score = NumericScore | BooleanScore | CategoricalScore | TextScore;

type EvaluationResult = {
  scores: Score[];
};

function evaluate({
  observation: { input, output, metadata, toolCalls },
  experiment,
}: EvaluationContext): EvaluationResult {
  const itemExpectedOutput = experiment?.itemExpectedOutput;
  const itemMetadata = experiment?.itemMetadata;
  const outputPresent = output != null;

  return {
    scores: [
      {
        name: "Output present",
        value: outputPresent,
        dataType: "BOOLEAN",
        comment: outputPresent
          ? "Observation output is present."
          : "Observation output is missing.",
        metadata: {
          rule: "output_present",
          hasInput: input != null,
          hasObservationMetadata: metadata != null,
          toolCallCount: toolCalls.length,
          hasExpectedOutput: itemExpectedOutput != null,
          hasExperimentMetadata: itemMetadata != null,
        },
      },
    ],
  };
}
```

| Field                                                                                             | Description                                                                                         |
| ------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `ctx.observation.input`                                                                           | The input recorded on the observation selected by the evaluator target.                             |
| `ctx.observation.output`                                                                          | The output recorded on the observation selected by the evaluator target.                            |
| `ctx.observation.metadata`                                                                        | The metadata recorded on the observation.                                                           |
| `ctx.observation.tool_calls` (Python) / `ctx.observation.toolCalls` (TypeScript)                  | Ordered calls with `id`, `name`, `arguments`, `type`, and `index`. Valid JSON arguments are parsed. |
| `ctx.experiment`                                                                                  | Present only when the evaluator runs on an experiment.                                              |
| `ctx.experiment.item_expected_output` (Python) / `ctx.experiment.itemExpectedOutput` (TypeScript) | Expected output from the experiment item.                                                           |
| `ctx.experiment.item_metadata` (Python) / `ctx.experiment.itemMetadata` (TypeScript)              | Metadata from the experiment item.                                                                  |

<a id="trace-context"></a>
### Trace context

Trace evaluators receive the trace's [messages](../../observability/features/messages.md), grouped into threads. `ctx.observation` and `ctx.experiment` are not set, so code written only for observations fails on traces; to handle both, see [Observations and traces in one evaluator](#observations-and-traces). Types not defined below, such as `Score` and `EvaluationResult`, are the same as in the [observation context](#observation-context).

**Python**

```python
from dataclasses import dataclass, field
from typing import Any


@dataclass
class TraceContext:
    threads: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class EvaluationContext:
    observation: ObservationContext | None = None
    experiment: ExperimentContext | None = None
    trace: TraceContext | None = None
    target_type: str = "observation"


def evaluate(ctx: EvaluationContext) -> EvaluationResult:
    """Evaluates one trace's messages and returns one or more Langfuse scores."""
    message_count = sum(len(thread["messages"]) for thread in ctx.trace.threads)

    return EvaluationResult(
        scores=[
            Score(
                name="Message count",
                value=message_count,
                data_type="NUMERIC",
                comment="Messages across all threads of the trace.",
            )
        ]
    )
```

**TypeScript**

```ts
type JsonValue =
  | string
  | number
  | boolean
  | null
  | JsonValue[]
  | { [key: string]: JsonValue };

type TextPart = { type: "text"; text: string; refusal?: true };

type ReasoningPart = {
  type: "reasoning";
  content:
    | { kind: "text"; text: string; signature?: string }
    | { kind: "redacted"; data: string }
    | { kind: "encrypted"; data: string }
    | { kind: "data"; value: JsonValue };
};

type FilePart = {
  type: "file";
  mediaType?: string;
  filename?: string;
  reasoning?: true;
  content:
    | { kind: "url"; url: string }
    | { kind: "base64"; data: string }
    | { kind: "reference"; id: string };
};

type DataPart = { type: "data"; name?: string; value: JsonValue };

type CustomPart = { type: "custom"; kind: string; value: JsonValue };

type ToolCallPart = {
  type: "tool-call";
  toolCallId: string | null;
  toolName: string;
  input: JsonValue;
  toolType?: string;
  providerExecuted?: boolean;
  invalid?: true;
};

type ToolResultPart = {
  type: "tool-result";
  toolCallId: string | null;
  toolName?: string;
  isError?: boolean;
  output:
    | { type: "text"; value: string }
    | { type: "json"; value: JsonValue }
    | {
        type: "content";
        value: (TextPart | ReasoningPart | FilePart | DataPart | CustomPart)[];
      };
};

type MessagePart =
  | TextPart
  | ReasoningPart
  | ToolCallPart
  | ToolResultPart
  | FilePart
  | DataPart
  | CustomPart;

type TraceMessage = {
  role: "system" | "user" | "assistant" | "tool";
  parts: MessagePart[];
};

type TraceThread = { messages: TraceMessage[] };

type TraceEvaluationContext = {
  targetType: "trace";
  trace: {
    threads: TraceThread[];
  };
};

type ObservationEvaluationContext = {
  targetType: "observation";
  observation: {
    input: any;
    output: any;
    metadata: any;
    toolCalls: ToolCall[];
  };
  experiment:
    | {
        itemExpectedOutput: any;
        itemMetadata: any;
      }
    | undefined;
};

type EvaluationContext<T extends "observation" | "trace" = "observation"> =
  Extract<
    ObservationEvaluationContext | TraceEvaluationContext,
    { targetType: T }
  >;

function evaluate(ctx: EvaluationContext<"trace">): EvaluationResult {
  const messageCount = ctx.trace.threads.reduce(
    (count, thread) => count + thread.messages.length,
    0,
  );

  return {
    scores: [
      {
        name: "Message count",
        value: messageCount,
        dataType: "NUMERIC",
        comment: "Messages across all threads of the trace.",
      },
    ],
  };
}
```

| Field                                                      | Description                                                                                                                                                                           |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ctx.trace.threads`                                        | The trace's threads, ordered by when they started. Each thread has `messages`.                                                                                                        |
| `role`                                                     | The message role: `system`, `user`, `assistant`, or `tool`.                                                                                                                           |
| `parts`                                                    | The message content: `text`, `reasoning`, `tool-call`, `tool-result`, `file`, `data`, or `custom` parts. In Python, threads, messages, and parts are dictionaries with the same keys. |
| `ctx.target_type` (Python) / `ctx.targetType` (TypeScript) | `"trace"` for trace evaluators.                                                                                                                                                       |

<a id="observations-and-traces"></a>
### Observations and traces in one evaluator

One code evaluator can score both observations and traces. Check `ctx.target_type` (Python) or `ctx.targetType` (TypeScript), then read `ctx.observation` or `ctx.trace`. The value is `"trace"` on trace rules and `"observation"` on observation rules and in experiments, and only that target's context is set. In TypeScript, type the function as `evaluate(ctx: EvaluationContext<"observation" | "trace">)` so the check narrows `ctx`.

**Python**

```python
def evaluate(ctx: EvaluationContext) -> EvaluationResult:
    """Scores an observation or a trace, depending on the rule that runs it."""
    if ctx.target_type == "trace":
        has_answer = any(
            message["role"] == "assistant"
            for thread in ctx.trace.threads
            for message in thread["messages"]
        )
    else:
        has_answer = ctx.observation.output is not None

    return EvaluationResult(
        scores=[
            Score(
                name="Has answer",
                value=has_answer,
                data_type="BOOLEAN",
                comment=f"Scored one {ctx.target_type}.",
            )
        ]
    )
```

**TypeScript**

```ts
function evaluate(
  ctx: EvaluationContext<"observation" | "trace">,
): EvaluationResult {
  const hasAnswer =
    ctx.targetType === "trace"
      ? ctx.trace.threads.some((thread) =>
          thread.messages.some((message) => message.role === "assistant"),
        )
      : ctx.observation.output != null;

  return {
    scores: [
      {
        name: "Has answer",
        value: hasAnswer,
        dataType: "BOOLEAN",
        comment: `Scored one ${ctx.targetType}.`,
      },
    ],
  };
}
```

Attach the evaluator to an observation rule and a trace rule. To test both branches, switch between **Observations** and **Traces** under **Evaluate**.

### Score fields

| Field                    | Description                                                                                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                   | Required score name.                                                                                                                            |
| `value`                  | Required score value.                                                                                                                           |
| `data_type` / `dataType` | Required score data type. Supported values are [`NUMERIC`, `CATEGORICAL`, `BOOLEAN`, and `TEXT`](../scores/overview.md#score-types). |
| `comment`                | Optional reasoning or explanation stored with the score.                                                                                        |
| `config_id` / `configId` | Optional score config ID. When provided, the score must satisfy the referenced [score config](https://langfuse.com/faq/all/manage-score-configs).                   |
| `metadata`               | Optional metadata stored with the score.                                                                                                        |

## Example: Exact match

This example returns a boolean score that passes when the observation output exactly matches the experiment item's expected output.

**Python**

```python
def evaluate(ctx: EvaluationContext) -> EvaluationResult:
    """Evaluates one observation and returns one or more Langfuse scores."""
    expected_output = (
        ctx.experiment.item_expected_output if ctx.experiment is not None else None
    )
    matches_expected_output = (
        expected_output is not None and ctx.observation.output == expected_output
    )

    return EvaluationResult(
        scores=[
            Score(
                name="Exact match",
                value=matches_expected_output,
                data_type="BOOLEAN",
                comment=(
                    "Output exactly matches the expected output."
                    if matches_expected_output
                    else "Output does not match the expected output."
                ),
            )
        ]
    )
```

**TypeScript**

```ts
/**
 * Evaluates one observation and returns one or more Langfuse scores.
 */
function evaluate({
  observation: { input, output, metadata },
  experiment,
}: EvaluationContext): EvaluationResult {
  const itemExpectedOutput = experiment?.itemExpectedOutput;
  const itemMetadata = experiment?.itemMetadata;
  const matchesExpectedOutput =
    itemExpectedOutput != null && output === itemExpectedOutput;

  return {
    scores: [
      {
        name: "Exact match",
        value: matchesExpectedOutput,
        dataType: "BOOLEAN",
        comment: matchesExpectedOutput
          ? "Output exactly matches the expected output."
          : "Output does not match the expected output.",
        metadata: {
          hasInput: input != null,
          hasObservationMetadata: metadata != null,
          hasExperimentMetadata: itemMetadata != null,
        },
      },
    ],
  };
}
```

<a id="multi-threaded-agents"></a>
## Multi-threaded agents

Observation evaluators work the same in single-threaded and multi-threaded applications. Each one scores a single step within the trace, such as one sub-agent's LLM call, so you set it up the same way however complex the agent is. Trace evaluators read every thread in the trace, in the order the threads started, so the first thread can be a guardrail or sub-agent rather than the main agent's thread.

`ctx.trace.threads` holds every thread, including nested threads that the trace preview hides by default. Loop over it to score all threads, as the [trace context](#trace-context) example does, or select one by index, for example `ctx.trace.threads[1]` for the second thread. See the [`trip-planner` example](llm-as-a-judge.md#multi-threaded-agents) for how indices map to the threads in the trace preview.

See [Multi-threaded applications](../../observability/features/messages.md#multi-threaded) for how threads are built.

<a id="debug-code-evaluator-executions"></a>
## Debug code evaluator executions

Every code evaluator execution creates a trace, giving you complete visibility into the evaluation process. This lets you inspect the selected inputs and outputs, experiment context, runtime latency, returned scores, logs, and errors.

You can show code evaluator execution traces by filtering for the environment `langfuse-code-eval` in the tracing table:

  ![Tracing table filtered to code evaluator
  executions](https://langfuse.com/images/docs/code-evaluators/debugging.png)

**Code evaluator execution status**

- **Completed**: Evaluation finished successfully and returned valid scores.
- **Error**: Evaluation failed (click the execution trace ID for inputs, outputs, latency, logs, and error details).
- **Pending**: Evaluation is queued and waiting to run.

Use the evaluator test run before enabling a new evaluator. It is the fastest way to validate the selected observation or trace data, experiment context, score names, score values, and score data types.

<a id="runtime-constraints"></a>
## Runtime constraints

Code evaluators are intended for compact, deterministic checks that can run quickly and safely for many observations.

  Need a specific third-party library or network access for code
  evaluators? Please share your use case in [GitHub
  Discussions](https://github.com/orgs/langfuse/discussions). Your feedback
  helps us understand where broader runtime support would be useful.

| Constraint        | Limit / guidance                                                                                                                                                                                                                                           |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Languages         | Write evaluators in Python or TypeScript. On self-hosted deployments, Python requires the `aws-lambda` or `external` dispatcher; `insecure-local` supports TypeScript/JavaScript only.                                                                     |
| TypeScript syntax | Use [erasable TypeScript syntax](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-8.html#the---erasablesyntaxonly-option). Type annotations and interfaces are fine; avoid enums, namespaces, decorators, and parameter properties. |
| Dependencies      | Use the language standard library ([Python](https://docs.python.org/3/library/index.html) & [TS/JS](https://nodejs.org/download/release/latest-v24.x/docs/api/all.html)). Third-party packages are not available in the evaluator runtime.                 |
| Network access    | Evaluators run without network egress. Keep all required data in the observation or experiment context.                                                                                                                                                    |
| Runtime limit     | Evaluators must complete within 2 seconds.                                                                                                                                                                                                                 |
| Result shape      | Return at least one score from `evaluate`.                                                                                                                                                                                                                 |
| Source size       | Keep evaluator source code under 256 KB.                                                                                                                                                                                                                   |
| Input size        | Keep the dispatch payload, including source code and selected variables, under 5.5 MB.                                                                                                                                                                     |
| Result size       | Keep evaluator results under 256 KB.                                                                                                                                                                                                                       |

## FAQ

### How do I debug timeout errors?

Timeouts usually mean the evaluator is doing too much work for the 2 second runtime limit or trying to access the network. Network requests are blocked by the runtime and can surface as timeout errors.

To debug this, run the evaluator on a small sample observation, remove network calls, avoid large loops or expensive parsing, and reduce the amount of input, output, metadata, or experiment context selected for the evaluator.

### Can I use third-party packages?

No. Code evaluators currently support standard libraries only. If your evaluation requires a third-party package, run that logic in your own infrastructure and ingest the result with [Scores via API/SDK](scores-via-api-sdk.md).

### Why does the experiment context sometimes not exist?

`ctx.experiment` is only present when the evaluator runs on an experiment. When evaluating production traffic, write your code so it handles `ctx.experiment` being `None` in Python or `undefined` in TypeScript.

### Can I create code evaluators via API or SDK?

Yes. In addition to the Langfuse UI, the stable public evaluator endpoints accept `type: "code"` to create code evaluators and reference them from evaluation rules, including [trace rules](llm-as-a-judge.md#api). See the [Evaluators API reference](https://api.reference.langfuse.com/#tag/evaluators).

If you want to run deterministic evaluation logic in your own application or CI pipeline, use [Scores via API/SDK](scores-via-api-sdk.md) to ingest the resulting scores into Langfuse.

### Why can't I find code evaluator execution traces?

Code evaluator executions use the internal environment `langfuse-code-eval`. Internal environments are hidden from the default tracing view, so filter the tracing table by `environment = langfuse-code-eval` or open the execution trace from the related score.

### How do I configure code evaluators on self-hosted Langfuse?

For self-hosted deployments, configure the code evaluator dispatcher and execution worker in [Code evaluators](https://langfuse.com/self-hosting/configuration/code-evaluators).

The only SDK requirement is OpenTelemetry-based ingestion:

- Python SDK v3+ (OTel-based). If you are on Python SDK v2, see the [Python v2 → v3 migration guide](../../observability/sdks/upgrade-path/python-v2-to-v3.md).
- JS/TS SDK v4+ (OTel-based). If you are on JS/TS SDK v3, see the [JS/TS v3 → v4 migration guide](../../observability/sdks/upgrade-path/js-ts-v3-to-v4.md).

Trace evaluators need Python SDK v4+ or JS/TS SDK v5+; see [Incompatible SDK version or ingestion method](https://langfuse.com/faq/all/trace-evaluation-not-running#ingestion).

[Ask another question](../../ask-ai.md)

## GitHub Discussions

If you run into issues with one of the runtime constraints, or if a constraint blocks an important evaluation use case, please contribute details in GitHub Discussions.
