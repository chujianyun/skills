# What does a good trace look like?

You see traces appearing in Langfuse, but how do you know if you've done it well? Here are a couple of things you can look at and optimize.

Trace structure is not just cosmetic — many Langfuse features build on top of it:

- [LLM-as-a-judge evaluators](../evaluation/evaluation-methods/llm-as-a-judge.md) target observations by name and type, and read their input and output.
- [Dashboards](../metrics/features/custom-dashboards.md) filter and aggregate metrics by trace and observation names.
- [Dataset experiments](../evaluation/experiments/datasets.md) compare trace input and output across runs.
- Saved views on the tracing table reference names and attributes.

A well-structured trace makes debugging faster today, and stable names with meaningful input/output keep your evaluators, dashboards, and experiments working as your application evolves.

## What's the scope of one trace?

Langfuse's [data model](concepts.md) has three levels of grouping: observations (individual steps) are grouped into traces via a `trace_id`, and traces can be grouped into sessions via a `session_id`.

A trace represents one self-contained unit of work in your application. Good examples of a typical trace:

- One chatbot turn (user sends a message, your app retrieves context, calls the LLM, returns a response)
- One agent run (the agent receives a task, reasons, calls tools, and produces a result)
- One pipeline execution (a document comes in, gets chunked, embedded, and stored)

If multiple of these happen in sequence, e.g. a multi-turn conversation, or several agent runs that feed into a final report, that's where [sessions](features/sessions.md) come in. Each step is its own trace, and the session ties them together. For a chatbot this means one trace per turn and one session per conversation — you don't know upfront when a conversation ends, and the per-turn model keeps traces small and easy to navigate in the session view.

A trace shows up in the Langfuse UI as a trace tree and an [agent graph](features/agent-graphs.md):

![Trace tree](../../assets/images/docs/faq/good-trace-tree.png)

![Agent graph](../../assets/images/docs/faq/good-trace-agent-graph.png)

## Look at the trace tree

When you click on a trace, you see the trace tree. There are a few things you can check:

### Are the right steps showing up?

You should see your LLM calls, tool calls, and other important steps represented in the tree. They should have the correct [observation type](features/observation-types.md).

For example

- an LLM call should show up as a  `generation`. This is important because a `generation` can carry [cost, token usage, and model information](#track-model-tokens-and-cost-on-generations), and only generations create the trace's [messages](features/messages.md).
- a tool call should show up as a  `tool`. You can then filter on tool call observations when you create [LLM-as-a-judge](../evaluation/evaluation-methods/llm-as-a-judge.md) evaluators.

Framework integrations typically set these types automatically. If you're instrumenting manually, you can set them via the `as_type` parameter (Python) or `asType` (JS/TS). See the [observation types docs](features/observation-types.md) for a full list.

### Is it nested correctly?

A tool call should nest under the `agent` or `span` [observation](concepts.md#observations-traces-and-sessions) that orchestrates the step, as a sibling of the `generation` that requested it, so the tree shows which step each action belongs to instead of leaving tool calls dangling at the trace root.

Framework integrations usually get this right automatically. If you're instrumenting manually, see [nesting observations](sdks/instrumentation.md#nesting-observations).

**Beware of aggregating LLM calls.** You should see a  `generation` for each model invocation in an agent loop, interleaved with the  `tool` calls it requested. Avoid wrapping the whole loop in one parent generation that only records the final output. This would make it impossible to:

- see what the agent decided after each tool result
- see the [thinking](#capture-thinking) behind each decision
- see which tool call has blown up your agent's context window (useful when optimizing cost)

**One generation wrapping the whole loop.** You only see aggregated cost and the final output.

![Agent loop collapsed into one generation](../../assets/images/docs/faq/good-trace-agent-collapsed-generation.png)

**Each model invocation as its own generation.** You can see thinking, tokens, and cost after every step.

![Agent loop with interleaved generations](../../assets/images/docs/faq/good-trace-agent-interleaved-generations.png)

<a id="capture-thinking"></a>
### Is thinking captured?

Reasoning models produce **thinking** (also called **reasoning**) before they answer or call a tool. You should always capture thinking on each `generation` in the tree. Thinking data is instrumental in debugging why the agent made certain decisions, like calling a specific tool/endpoint/etc.

### Is there noise you don't need?

Not every observation in the tree is useful for understanding what your application did. HTTP [observations](concepts.md#observations-traces-and-sessions), database queries, and framework internals often add clutter without giving you meaningful insight. If you see observations like these polluting your trace tree, you can [filter them out](https://langfuse.com/faq/all/unwanted-http-database-spans).

![Noisy observations in a trace tree](../../assets/images/docs/faq/good-trace-noisy-spans.png)

## Choose good names

Observation- and trace names are used in many places:

- When setting up [LLM-as-a-judge evaluators](../evaluation/evaluation-methods/llm-as-a-judge.md), you target specific observations by name.
- In [dashboards](../metrics/features/custom-dashboards.md), you can filter and aggregate metrics by observation name.
- In the tracing table, names help you quickly identify what each step does.

Because names are referenced in all these places, treat them like an API: when a name changes, evaluators, dashboard queries, and saved filters that target the old name silently stop matching. Pick names deliberately, and expect to keep them stable.

**Use active language.** Name observations after the action they perform, verb first: `classify-intent`, `retrieve-context`, `generate-response`, `summarize-results`. This makes the trace tree read like a description of what your application did, and makes filtering on a specific step easier.

**Keep dynamic values out of names.** Use `process-order`, not `process-order-8945` or `generate-response-retry-2`. A name should identify the operation, not a single execution of it — otherwise every trace produces new names and you can no longer group, filter, or target them. Put run-specific values in [metadata](features/metadata.md) instead. (This is the same low-cardinality rule that OpenTelemetry recommends for span names.)

Try not to name observations after the AI model used (`gpt-4o`, `claude-sonnet`). All filters, evaluators, and dashboards that reference the name break as soon as you swap models. The model is already a separate attribute on `generation` observations, use that instead.

## Choose meaningful input and output

In general, it's recommended that operations have an input and/or output. If an observation has neither, ask yourself if an observation is actually useful or if you can drop it.

The **root observation** deserves the most care: the trace-level input and output are derived from it. They are shown in the tracing table, read by evaluators, and compared across runs in [dataset experiments](../evaluation/experiments/datasets.md). Set them to what a reviewer needs at a glance — for a chatbot, the user message as input and the assistant response as output — not a raw JSON blob of function arguments. If you need the raw payload for debugging, put it in [metadata](features/metadata.md).

For your **most viewed observations**, take some extra care to set them up. You will likely create pre-filtered views on your tracing and session screens. The observations you filter for here are the ones that will get looked at the most. For these, ask yourself: **what do I need to see to quickly evaluate a trace/session at a glance?**

![Tracing table with input and output](../../assets/images/docs/faq/good-trace-tracing-table-io.png)

Typical input/output for `GENERATION` observations:

- For a chatbot: the user message (input) and the assistant response (output).
- For a RAG pipeline: the user query and the generated answer.
- For a classification task: the text being classified and the predicted label.

Most inputs/outputs can be rendered as readable, role-labeled messages rather than a raw JSON blob. If yours show up as raw JSON, check that they use a [supported message format](features/messages.md#supported-formats).

If your input and output fields are showing up empty unintentionally, see [why are the input and output of my trace empty?](https://langfuse.com/faq/all/empty-trace-input-and-output)

## Useful attributes

Observations have a number of attributes that can be useful for your use cases. These will allow you to go even further with filtering, scoring, and making dashboards.

### Add metadata for context

[Metadata](features/metadata.md) is a flexible key-value store on each observation. It's the right place for anything that is useful context but doesn't belong in the name or the input/output. Examples of metadata that is useful in practice:

- **Evaluation context**: Ground truth, expected behavior, or other context an [LLM-as-a-judge evaluator](../evaluation/evaluation-methods/llm-as-a-judge.md) needs but that isn't part of the actual input/output. Evaluators can reference metadata fields in their variable mapping.
- **Request context**: Internal request IDs, the API route or app version that handled the request, or the experiment variant / feature flags that were active. This lets you correlate a trace with your other systems and filter by rollout.
- **Retrieval context**: For RAG steps, things like the data source, number of chunks retrieved, or the index queried — useful when debugging why a retrieval step returned poor results.
- **Raw payloads**: Full request/response objects that would clutter the input/output fields but are occasionally needed for debugging.
- **Annotation context**: When doing manual review, metadata gives annotators extra information to make better judgments.

You can filter by metadata keys in the Langfuse UI, which is helpful when you need to find traces with specific characteristics.

<a id="track-model-tokens-and-cost-on-generations"></a>
### Track model, tokens, and cost on generations

If you want to understand what your LLM usage costs, broken down by model, by user, by feature, you need three things on your `generation` observations:

- **Model name**: Langfuse uses this to look up pricing in the [model pricing table](features/token-and-cost-tracking.md). If the model name doesn't match, Langfuse can't calculate cost automatically.
- **Usage details**: Input tokens, output tokens, and optionally cached tokens. This is what powers the token usage views in dashboards.
- **Cost details** (optional): If you want to override Langfuse's automatic pricing — for example, if you have a custom pricing agreement — you can pass cost explicitly.

Most [integrations](https://langfuse.com/integrations) capture all of this automatically. If you're instrumenting manually, see the [token and cost tracking docs](features/token-and-cost-tracking.md).

You can see these attributes on the `GENERATION` observation in the Langfuse UI.

![Generation attributes in Langfuse](../../assets/images/docs/faq/good-trace-generation-attributes.png)

<a id="use-tags-for-business-level-dimensions"></a>
### Choose attributes for filtering and reporting

Prefer [metadata](features/metadata.md#choosing-between-tags-and-metadata) for named attributes such as workflow, customer ID, and experiment variant. Use [tags](features/tags.md#choosing-between-tags-and-metadata) for a small set of independent labels.

When designing dashboard breakdowns, consider the number of distinct values, whether categories overlap, and which grouping dimensions your Langfuse version supports.

Tags are **immutable and must be set at observation creation time**, so use them for labels you know upfront.

If you need to label traces based on something determined after the fact, like an [LLM-as-a-judge](../evaluation/evaluation-methods/llm-as-a-judge.md) evaluation result, use [scores](../evaluation/overview.md) instead.

### Link prompts to traces

If you [manage your prompts in Langfuse](../prompt-and-skill-management/prompts/overview.md), you can [link them to your generations](../prompt-and-skill-management/features/prompt-link-to-traces.md). This lets you see which prompt version was used for a given trace, and track how metrics change across prompt versions. Useful when you're iterating on prompts and want to compare performance.

### Set the environment

Set the [environment](features/environments.md) attribute (`production`, `staging`, `development`) so that your test traces don't pollute production dashboards and evaluations.

### Track users with user IDs

Setting the [user ID](features/user-tracking.md) connects traces to specific users, which unlocks per-user views in Langfuse. Useful if you want to answer questions like:

- Which users are costing us the most?
- How does output quality vary across users?
- What does a specific user's usage pattern look like?

### Group related traces with session IDs

If your application involves multiple traces that logically belong together, group them into a [session](features/sessions.md). This gives you a session replay view where you can see the full interaction in sequence.

This makes sense when:

- You're building a chatbot (each user message creates a new trace, but the whole conversation is one session)
- You have multiple agents that each contribute to a final output (e.g., five agents that collaborate to produce a report)
- Your workflow spans multiple requests with human-in-the-loop steps in between

If your application is single-request/single-response with no continuity between calls, you probably don't need sessions.

![Sessions view in Langfuse](../../assets/images/docs/faq/good-trace-sessions-view.png)

<a id="session-trace"></a>
#### How to instrument traces with session IDs

To get a readable conversation in the session view:

- **Group the turns:** Set the same session ID (`session_id` in Python, `sessionId` in JS/TS) on every trace in the conversation. See the [session setup examples](features/sessions.md#set-up-sessions).
- **Repeat the conversation history:** Record each generation's input and output as role-labeled messages (`system`, `user`, `assistant`, `tool`). In each later generation's input, include the earlier messages followed by the new user message. Repeating that history across generations is how the session view connects the turns. Keep it faithful to what the model saw; put unrelated diagnostics in metadata. System messages alone do not connect turns.
- **Match tool calls to results:** Give each tool call a unique ID and include that same ID with its result.

## Multi-modal traces

Put user-provided images in the `user` message of a generation's input, and model-generated images in generation output. Use a supported content part or a Langfuse media reference; see [Multi-Modality and Attachments](features/multi-modality.md).
