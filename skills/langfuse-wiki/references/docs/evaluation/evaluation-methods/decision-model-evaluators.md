# Decision model evaluators

Decision models answer **typed questions** about an observation or trace instead of generating free-form text. Each Choice, Score, or Yes / no question writes one [score](../scores/overview.md).

They are often cheaper to run than [LLM-as-a-Judge](llm-as-a-judge.md), which is why you would use them when you do not need written reasoning. Use an LLM judge when you do, or [code evaluators](code-evaluators.md) for deterministic checks.

To see what these evaluators can run against, read more on [evaluation targets](../concepts.md#evaluation-targets).

<span id="how-jev-as-a-judge-works" />
<span id="why-use-jev-as-a-judge" />

  ![Decision-model evaluator with a Score question, mapped input, and live test results](../../../assets/images/docs/evaluation/configure-decision-model-evaluator.png)

<a id="set-up-step-by-step"></a>
## Set up step-by-step

<a id="connect-a-provider"></a>
### Set up an LLM connection

<span id="use-an-openai-decision-model" />
<span id="add-a-typesafe-connection" />
<span id="connect-openai" />
<span id="connect-google-ai-studio" />
<span id="connect-typesafe-jev" />
<span id="connect-system-one-compatible" />

Add an [LLM connection](../../administration/llm-connections.md) that serves a decision model under **Settings → LLM Connections** if you do not have one yet. See [provider-specific guidance](#provider-specific-guidance) for each provider.

<a id="create-a-jev-evaluator"></a>
### Create a decision-model evaluator

Go to the [Evaluators page](https://cloud.langfuse.com/project/~/evals) and click **New evaluator**. Under **Start from scratch**, choose **Decision model**, then select a connection and model.

  ![New decision model evaluator in the template gallery, with a Yes / no question](../../../assets/images/docs/evaluation/create-decision-model-evaluator.png)

<a id="question-types"></a>
### Define the questions

Add one question per criterion. For each question, pick the type, write the instruction, define the allowed answers, and set the score name. One evaluator can ask several questions in a single call.

| Question type | Langfuse score                                             | Example                                                                   |
| ------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Choice**    | Categorical score with the selected option                 | "Which team should handle this ticket?" → `billing`, `technical`, `sales` |
| **Score**     | Numeric score with the expected level, `0` to `levels - 1` | "How frustrated is the customer?" → `0` calm … `3` angry                  |
| **Yes / no**  | Numeric score with `P(true)` between `0` and `1`           | "Does the message request a refund?" → `0.93`                             |

  Keep each question **atomic**: one decision per question. If you are asking
  "is the answer correct and polite?", split it into two. Both run in the same
  call.

<a id="choose-the-scope"></a>
### Choose the scope

On the right, under **Evaluate**, choose whether the evaluator scores single observations or whole traces, then filter to representative samples.

**Observations**

Filter observations by type, name, metadata, or trace attributes such as tags. An observation evaluator sees only the matched observation, not its sibling or child observations. To score a whole trace, choose **Traces**, or filter on **Is Root Observation** and record the trace's overall input and output on the root observation.

**Traces**

Filter traces by trace attributes such as trace name, user ID, session ID, or tags, or by observation attributes such as name, type, model, or metadata. Langfuse checks the filters against each observation in the trace. A trace matches if at least one observation matches all filters, so **Name** `= guardrail` with **Provided Model Name** `= gpt-5` matches only traces whose guardrail step itself used `gpt-5`.

A trace evaluator reads the trace's [messages](../../observability/features/messages.md), not only the observation that matched. An observation rule scores each matching observation, while a trace rule scores the whole trace once it stops receiving observations, however many of its observations match.

<a id="build-the-state"></a>
### Build the state

<span id="map-the-model-input" />

The state is the input the decision model evaluates. How you map it depends on the provider; see [provider-specific guidance](#provider-specific-guidance).

**Observations**

Map the observation data the model should evaluate, such as its input and output.

**Traces**

The state has a single `messages` key that reads the trace's messages. If the trace has several threads, see [Multi-threaded agents](#multi-threaded-agents).

### Test the evaluator

Select a sample and run the evaluator. The test panel shows one row per question with its probability distribution and confidence where available, along with the estimated cost. Use **Raw output** to inspect the provider request.

**Observations**

The sample shows the observation's input, output, and metadata.

**Traces**

The sample shows the trace's messages, the same data the evaluator reads. A trace without messages shows **This trace cannot be evaluated**; see [Why does my trace have no messages?](https://langfuse.com/faq/all/trace-has-no-messages)

### Save the evaluator

After saving, you can:

- Create a [rule](../concepts.md#evaluators-and-rules) from the filters you used to select test samples, or attach the evaluator to an existing rule to run it on incoming observations or traces. The rule uses the scope you tested with, and the scope is fixed after creation.
- Continue without a rule. Observation evaluators also work in [batch evaluation](../concepts.md#batch-evaluation) and [prompt experiments](../experiments/experiments-via-ui.md).

<a id="provider-specific-guidance"></a>
## Provider-specific guidance

- [How do I use Google AI Studio decision models?](https://langfuse.com/faq/all/decision-model-google-ai-studio)
- [How do I use OpenAI decision models?](https://langfuse.com/faq/all/decision-model-openai)
- [How do I use System One-compatible decision models?](https://langfuse.com/faq/all/decision-model-system-one)
- [How do I use TypeSafe Jev?](https://langfuse.com/faq/all/decision-model-typesafe-jev)

[Ask another question](../../ask-ai.md)

<a id="multi-threaded-agents"></a>
## Multi-threaded agents

Observation evaluators work the same in single-threaded and multi-threaded applications. Each one scores a single step within the trace, such as one sub-agent's LLM call, so you set it up the same way however complex the agent is. Trace evaluators read every thread in the trace, in the order the threads started, so the first thread can be a guardrail or sub-agent rather than the main agent's thread.

The `messages` key reads the first thread by default. To evaluate another thread, map the key to that thread's messages, for example `$[1].messages` for the second thread. See the [`trip-planner` example](llm-as-a-judge.md#multi-threaded-agents) for how each entry under **Threads** maps to a thread in the trace preview.

See [Multi-threaded applications](../../observability/features/messages.md#multi-threaded) for how threads are built.

## FAQ

### Why is my Yes / no score a number and not a boolean?

Decision models return the probability that the statement is true, not a hard label. Langfuse stores that probability as a numeric score between `0` and `1` so you keep the calibration. Choose a threshold when you filter or alert, for example `>= 0.7`. If you need a boolean, use a Choice question with `yes` and `no`.

### Can I use decision-model evaluators in experiments and batch evaluation?

Yes. They run on incoming observations and traces through rules, on historical observations through [batch evaluation](../concepts.md#batch-evaluation), and on [experiments](../experiments/experiments-via-ui.md). Map the experiment fields your questions need into the provider input.

<a id="create-via-api"></a>
### Can I create decision-model evaluators via API?

Yes. The stable public evaluator endpoints accept `type: "decision_model"`, and evaluation rules can reference these evaluators. In the API, Yes / no questions use the type `boolean`, and on [trace rules](llm-as-a-judge.md#api) the `messages` key maps to the `threads` source. See the [Evaluators API reference](https://api.reference.langfuse.com/#tag/evaluators).

<span id="debug-executions" />
<span id="scores" />

### How do I debug a decision-model run?

Every run creates an execution trace in the internal environment `langfuse-llm-as-a-judge`, named `Execute evaluator: <evaluator name>`. Internal environments are hidden from the default tracing view: filter by `environment = langfuse-llm-as-a-judge` or open the trace from a score.

Probabilities and confidence are stored in score metadata where the provider returns them, not in the score value.

<span id="limits" />

### What are the limits?

| Constraint              | Limit / guidance                     |
| ----------------------- | ------------------------------------ |
| Questions per evaluator | 1 to 50, all answered in one call.   |
| Choice options          | 2 to 255 options with unique values. |
| Score levels            | 2 to 10 ordered levels.              |

Input and questions are sent through the selected connection. Review your provider terms, and use [masking](../../observability/features/masking.md) where needed. Input size limits and refusal behavior depend on the provider; see [provider-specific guidance](#provider-specific-guidance). Keep the input focused on the data needed for the decision.

[Ask another question](../../ask-ai.md)

## Related resources

- [Catching conversation signals in Langfuse](https://langfuse.com/blog/2026-09-23-catching-conversation-signals-in-langfuse): score production chat with the User Conversation Signal template.
- [Using TypeSafe's Jev for evals](https://langfuse.com/blog/2026-09-18-using-typesafes-jev-for-evals): what Jev is good for and a walkthrough of Jev-as-a-judge.
- [Writing good evaluators](https://langfuse.com/academy/evaluate/writing-evaluators): how to define criteria that hold up.
- [TypeSafe documentation](https://docs.typesafe.ai/introduction): question primitives, model versions, and known limitations.
