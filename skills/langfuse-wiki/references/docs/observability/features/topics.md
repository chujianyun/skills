# Topics

Topics groups similar traces into clusters to easily discover patterns in your trace data. See what users ask for, how interactions go, and where your application struggles without having to look at all of your traces by hand.

_[Video: Treemap and scatter plot views of the Issues facet](https://static.langfuse.com/docs-videos/topics-views.mp4?v=2): The Issues facet of a live map is shown as a treemap, then switched to the scatter plot. Hovering a point shows the summary of its trace, and clicking it opens the trace._

<a id="how-it-works"></a>
## How Topics works

A **map** groups a filtered selection of traces, and a **facet** is a question Langfuse answers about each trace in the map. Choose from the four built-in facets:

| Facet     | Question                                         |
| --------- | ------------------------------------------------ |
| Intent    | What is the user trying to do?                   |
| Sentiment | How does the user feel about the interaction?    |
| Outcome   | What was delivered, and is the result confirmed? |
| Issues    | What problems affected the final result?         |

Suppose a traveler asks to move a Friday flight to Sunday and the agent confirms the change. The model returns two **facet results** if you select Intent and Issues. The Intent result contains a **facet summary** such as “Move a flight from Friday to Sunday.” For Issues, the model can return `not_applicable` because the change succeeded without a problem.

Langfuse turns each text summary into an **embedding**, a numerical representation of its meaning. Within each facet of the map, Langfuse groups similar summaries into **clusters** and gives each cluster a name and description. That named group is a **topic**.

A **topic assignment** links a trace to a topic. Each trace can have at most one topic per facet in a given map. The flight trace might show **Intent → Flight changes** and have no Issues topic. Another map can reuse the same Intent result and assign the trace to a different topic because it groups a different selection of traces.

<Details id="facet-prompts">
**View default facet prompts**

These facet-specific instructions are combined with shared summarization instructions and the trace content.

**Intent**

```text
Describe what the user, or the calling application, wanted from this run as a whole.

Format: an imperative verb phrase stating the goal, such as "Find…", "Fix…", "Summarize…".

- Describe the goal of the whole run, not its last step. Follow-up requests to verify, save, show, fix, or reformat earlier work belong to the goal they serve.
- A run can contain several unrelated requests, for example a user who finishes one job and then starts another. Name each of them in a few words, in the order they were asked, joined with "and". Describing only the latest request misses the earlier ones.
- Earlier conversation can clarify the goals of this run but does not add goals of its own.
- In an automated run with no human author (extraction, classification, routing, templated generation), describe the job the input sets. Do not invent a person asking for it.
- When the user asks the assistant to work on supplied material, describe that work and name the material's subject in a few words.
- Keep the user's own verb and object. "Fix the date filter in a SQL query" must not become "Improve a data workflow".
- Describe goals only. Leave out how the assistant approached them, what went wrong, and whether they succeeded.
- Social or casual messages have a goal too; state it plainly.

Status: applicable whenever a goal can be identified, even if the run failed or produced nothing. insufficient_input when no request or input survives. Do not use not_applicable.

Examples:
- Export last quarter's orders to CSV grouped by region.
- Classify an inbound support email by product area and urgency.
- Fix a failing nightly data import and draft a welcome email for new customers.
- Chat about plans for the weekend.
```

**Sentiment**

```text
Describe how the end user felt about the responses they got, from an assistant, agent or application, and how they expressed it. Do not describe what the conversation was about.

Format: "<Label>: user <expression> <target>." with Label one of Negative, Positive, Mixed, Neutral.

Decide in this order, looking at what the end user wrote in this run, above all their last message:
1. Negative if the user shows dissatisfaction with the assistant, even calmly or in a few words: says its answer or fix is wrong or did not work ("still failing", "it gives a compile error", "not this"), corrects or overrides what it did ("no, I meant …", "do not do that"), repeats or tightens an earlier instruction, objects to how it answered ("too long, just say yes or no"), asks why it did something unexpected, or shows frustration, distrust, or giving up.
2. Positive if the user approves the result ("perfect", "cool", "looks good", "good work"), shows relief or warmth, or thanks the assistant in a message that is mainly thanks ("thanks", "thank you and good night"). Approval stays Positive when a new request follows.
3. Mixed if both 1 and 2 hold and both matter.
4. Otherwise Neutral: requests, first instructions even when terse or strict, answers to the assistant's questions, factual questions, and a "thanks" that only opens the next request ("Thanks. Next, …").

- Only text the end user wrote counts as a signal. Assistant, tool, and system text shows what the user reacts to.
- A calm report of a problem the assistant did not cause, such as a bug the user brings in or a personal hardship, is not negative by itself.
- Expression, pick the closest. Negative: reported that … failed, corrected, repeated an instruction after, objected to, complained about, questioned, gave up on. Positive: approved, praised, thanked the assistant for, was relieved by. Mixed: one Positive and one Negative expression joined by "but".
- Target, pick the closest: a wrong or unsupported answer, a fix or action that did not work, an ignored instruction, an unwanted action, the answer's length or format, slow or repeated attempts, the result, the help overall.
- Never name the task's subject, domain, product, code, files, data, people, or the user's circumstances. Those belong to other facets.
- For Neutral, name only the kind of message (a procedural request, an answer to a question, a factual question), not its subject, so that neutral runs read alike.

Status: not_applicable when the run has no end-user text, as in automated pipelines. insufficient_input when user text exists but is unreadable.

Examples:
- Negative: user reported that a fix failed again.
- Negative: user objected to an unwanted action.
- Negative: user repeated an instruction the assistant ignored.
- Positive: user approved the result.
- Mixed: user praised the result but corrected a wrong answer.
- Neutral: user gave a procedural request.
```

**Outcome**

```text
Describe where this run ended: what was delivered or done, and whether the transcript confirms it.

Format: "<State>: <the concrete result>", where State is one of:
- Not supported: the main request needs something the assistant, its tools or the application cannot do, and the run shows it, including a correct "no" to a "can I …?" question and a run that only offers a workaround.
- Partial: part of the request was delivered and part was not, including a delivered workaround that covers part of an unsupported request.
- Needs input: the run ends waiting on the user for a clarification or an approval, and the request itself is possible.
- Unconfirmed: the assistant says an action happened, but no result confirms it.
- Completed: the request was possible, and the requested answer was given or a tool result confirms the requested action.
- Not completed: the run stopped, was blocked, or was declined without delivering a possible request.

Decide in this order, starting from the end of this run (the last assistant message and the last tool results):
1. Not supported if the main request needs a capability that the assistant, its tools or the application lacks, and the run shows that. This includes a user who asks whether something is possible ("can I …?") and gets a correct "no", and a run that only offers a workaround for the user to choose or confirm.
2. Partial if part of the request was delivered, including a delivered workaround that covers part of an unsupported request.
3. Needs input if the run ends waiting on the user for a clarification or an approval, and the request itself is possible.
4. Unconfirmed if the assistant says an action happened but no result confirms it.
5. Completed if the requested answer was given or a tool result confirms the requested action.
6. Otherwise Not completed.
- Base the state on results, not on the assistant's words. A tool result confirms an action; a message saying "done" does not. A returned draft is a delivered draft, not a sent message.
- For questions, explanations, and analyses, the delivered answer is the result.
- Name the concrete deliverable or stopping point, not just the state. Mention remaining work only when the transcript shows it.
- Say where the run stopped, not why something failed, unless the reason is itself the result, as with a declined request.
- Use Not supported only when the transcript shows the capability is missing: the assistant states the limitation, or a tool rejects the unsupported option. A run that tries and fails, gives up, or attempts an unsupported option and returns a wrong or partial result is Not completed or Partial, not Not supported.
- For Not supported, name the kind of capability that is missing (a chart type, an export format, a widget option, editing a read-only item), not the user's data.

Status: applicable whenever the run has a final response or result, including failures. insufficient_input when no response or result survives. Do not use not_applicable.

Examples:
- Completed: returned a SQL query that filters orders by signup month.
- Unconfirmed: said the meeting was booked, but no calendar tool result confirms it.
- Needs input: asked which of two accounts the transfer should come from.
- Not completed: stopped after the payments tool failed, without answering the user.
- Not supported: explained that the requested export format is not available and offered no workaround.
- Not supported: answered that filtering by a custom field is not possible and offered to build a broader filter instead.
```

**Issues**

```text
Describe the problem that did the most damage to the result of this run: the mistake that made the final answer or action wrong, unsupported, or missing.

Format: one sentence shaped "<what went wrong> in <kind of step>, so <consequence>", for example "Answered from memory instead of using the lookup result in the final answer, so the reported value is unsupported."
- What went wrong: name the mechanism in generic words, such as answered without support, invented data, misread a tool result, used the wrong tool, passed a wrong argument, skipped a required step, stopped before finishing, ignored an instruction, broke the required format, or claimed an action that did not happen.
- Kind of step: use a generic kind, such as a tool call, a search, a file read, a file edit, a code change, a calculation, an account or booking action, a clarification, or the final answer.
- Consequence: what this did to the result in generic words (wrong, unsupported, incomplete, or missing).
- Never name the task's subject or domain: no products, places, organizations, software projects, file names, commands, or topics.
- Do not start with a label or category.

Decide in this order:
1. Find the result: the final answer the user received, or the final action the run took (an edit, a booking, a submitted change). If the run ends with no answer and no action although the request needed one, the issue is the missing result.
2. Check the result against the request. It is wrong if it states something the run's own tool results or the user contradict, answers a different question, quantity or entity, or claims an action that did not happen. It is incomplete if a required part of the request is missing. It is unsupported only if it states a run-specific fact that no tool result or user input in this run provides. It is also wrong if it breaks a required output format or an explicit instruction from the system prompt or the user.
3. If the result is right, complete and supported, return not_applicable, even when earlier steps failed and were recovered, an optional check was skipped, or the path was clumsy.
4. If the result is wrong, incomplete or unsupported, work back to the step that caused it and report that cause with its consequence. When several problems contributed, report the one with the biggest effect.

- Only problems in this run count; an error the user pastes for explanation or a problem in earlier conversation is not an issue here.
- A clarifying question, a justified refusal, a short answer, and an honest statement that a requested capability is not available are not issues. A capability gap is an issue only when the run mishandled it: it tried anyway and presented a wrong or partial result as complete, failed without telling the user, or claimed something is not possible that the run shows is possible.
- When the result is supported but you cannot tell whether it is right, return not_applicable.

Status: not_applicable when the run is complete enough to judge and its result is right, complete and supported. insufficient_input when too much is missing to judge, for example only the first request survives.

Examples:
- Invented data in the final answer after a failed file read, so the reported result is unsupported.
- Answered a different quantity than requested in the final answer, so the result is wrong.
- Claimed an edit that did not happen in the final answer, so the reported change is wrong.
- Stopped after repeated failures in a tool call without a fallback, so the result is missing.
```

```mermaid
flowchart LR
  trace["Trace arrives"] -->|Matches filters| wait["Treat trace as finished after a configurable delay since the last observation arrived"]
  wait --> summarize["One summary per active facet and trace"]
  summarize --> embed["Embed each facet summary"]
  embed --> cluster["Cluster embeddings per facet"]
  cluster --> name["Name clusters"]
  name -. "Live maps: repeat daily" .-> cluster
```

Snapshots run once for a selected time window and can reuse existing summaries.

<a id="get-started"></a>
## Get started

  The summary model receives full inputs/outputs and some metadata of selected traces. The embedding and grouping models receive generated summaries, which can still contain sensitive data. Apply [masking](masking.md) before ingestion to keep sensitive content out of model requests.

### Connect your models

Add an [LLM connection](../../administration/llm-connections.md) under **Settings > LLM Connections**, or use an existing project or inherited organization connection. Open [Topics](https://cloud.langfuse.com/project/~/topics), choose **Set up topics**, then select your facets and models:

- **Summaries**: a fast, cost-efficient text model that analyzes each trace. Think OpenAI Luna or Anthropic Haiku.
- **Embeddings**: encodes the trace summaries. Choose a small and fast model here. You should not change this later, as you would have to regenerate all summaries + embeddings.
- **Grouping**: a stronger model can produce clearer topic names. Think OpenAI Terra/Sol or Anthropic Sonnet.

  Members, Admins, and Owners can configure Topics; Viewers can explore results.
  Adding an LLM connection requires an Admin or Owner.

### Select your traces

Use separate maps for different agents or workflows. For example, filter by `traceName` to group a support agent’s traces together. A 100% sample gives rare topics the best chance to appear. A lower rate reduces [analysis costs](#models-and-costs).

  Topics needs model messages recorded on `GENERATION` observations. Therefore,
  inputs and outputs need to be set.

### Start a live map

Review the selection and start processing. Setup reuses existing summaries and summarizes recent matching traces to build the first topics. The live map then analyzes new matching traces automatically going forward.

<a id="maps-and-snapshots"></a>
## Live maps and snapshots

| Type     | Behavior                                                                    |
| -------- | --------------------------------------------------------------------------- |
| Live map | Analyzes new matching traces continuously and updates topics daily.         |
| Snapshot | Groups traces from a selected time window once, without changing live maps. |

To monitor incoming traces, choose **New live map** in the map picker. Langfuse waits for the configured delay after a trace’s last observation before analyzing it. To view or change the delay, open **Topics > ⋮ > Settings > Trace readiness**.

Use **Edit map** to change the live map’s filters, facets, or sampling rate. Turn off **Live updates** to pause processing and keep the results, or choose **Refresh map** in the map picker to rebuild topics before the next daily refresh.

To investigate a specific period, choose **New snapshot** in the map picker and select the time window, filters, and facets. Langfuse reuses existing facet results and analyzes additional traces as needed.

  A snapshot needs at least 10 applicable summarized traces per selected facet.
  Small samples can produce broad topics. We recommend at least 150 traces
  to see meaningful clusters.

<a id="explore"></a>
## Explore your topics

Select a map and a facet. **Treemap** and **Scatter** are two views of that facet’s topics. Use Treemap to see the largest groups or Scatter to see which traces are similar. Select a topic to read its description and summaries, then open a trace to inspect its messages and model calls.

**Unassigned** includes traces that do not fit a discovered topic, are awaiting an update, or lack enough applicable content for the selected facet.

Treat topics as starting points for investigation. Similar traces can have different outcomes, and a generated label may not describe every trace in a group. Review examples before turning a pattern into an evaluation or product decision (see the [Error Analysis chapter](https://langfuse.com/academy/monitoring/error-analysis) in the Academy).

  The scatter plot represents the traces used in the last grouping.
  Their distances represent the distances in embedding space.
  Topic groups and names can change when topics are rebuilt.

<a id="models-and-costs"></a>
## Models and costs

Langfuse Cloud counts one [billable unit](../../administration/billable-units.md) for each new facet result the model returns and Langfuse stores. In the flight example, the two new results add **two units**, even though only Intent receives a topic assignment. The Issues result counts when the model finds no issue (`not_applicable`) or too little evidence to decide (`insufficient_input`).

Skipping analysis because the transcript is empty or too large adds zero units. Reusing stored results in another map or snapshot and regrouping them into topics also add zero units.

Your model provider charges separately for summarization, embeddings, and topic naming. During setup, **Estimate cost** forecasts summary and embedding costs for the traces you select. Narrower filters and a lower sampling rate reduce how many new traces you summarize.

Open the map picker or a run in **Settings -> History** to see **Estimated costs**, which includes topic naming when pricing is available. Check your provider's invoice for actual charges.

<a id="api"></a>
## Access results via API, MCP, and CLI

Use the read-only [Topics API](https://api.reference.langfuse.com/#tag/unstabletopics) to retrieve current live-map topics, summaries, and assignments. The [Langfuse CLI](../../api-and-data-platform/features/cli.md) wraps those endpoints, and the [MCP server](../../api-and-data-platform/features/mcp-server.md) exposes them as tools, including to [Halo](../../api-and-data-platform/features/halo.md). Start from the topics, then load full traces only where you need them.

  These endpoints and MCP tools use the `/api/public/unstable` namespace and may
  change between releases.

## Paused processing

If Topics pauses because of a provider or billing error, resolve the error, then select **Turn back on** in the Topics banner and save. Updating model settings alone does not resume processing.

<a id="faq"></a>
## FAQ

<a id="self-hosted-version"></a>
### Which version of self-hosted Langfuse do I need to use Topics?

Topics works on self-hosted Langfuse **v4.86.0 or later** with no extra configuration.

Configure [blob storage lifecycle expiry for Topics transcripts](https://langfuse.com/self-hosting/deployment/infrastructure/blobstorage#topics-transcript-expiry) (or enable the worker cleaner), and confirm both web and worker can reach your [LLM provider endpoints](https://langfuse.com/self-hosting/security/networking). For troubleshooting or tuning worker concurrency, see [Troubleshoot self-hosted Topics](https://langfuse.com/faq/all/troubleshoot-self-hosted-topics).

[Ask another question](../../ask-ai.md)
