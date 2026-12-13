# Langfuse Overview

Langfuse is an open-source AI engineering platform ([GitHub](https://github.com/langfuse/langfuse)) that helps teams collaboratively debug, analyze, and iterate on their AI agent applications. All platform features are natively integrated to accelerate the development workflow. Langfuse is open, self-hostable, and extensible ([_why Langfuse?_](https://langfuse.com/why)).

<a id="observability"></a>
## AI Observability

[Observability](observability/overview.md) is essential for understanding and debugging AI agent applications. Unlike traditional software, AI agent applications involve complex, non-deterministic interactions that can be challenging to monitor and debug. Langfuse provides comprehensive tracing capabilities that help you understand exactly what's happening in your application.

- Traces include all LLM and non-LLM calls, including retrieval, embedding, API calls, and more
- Support for tracking multi-turn conversations as sessions and user tracking
- Agents can be represented as graphs
- Capture traces via our native SDKs for Python/JS, 100+ library/framework integrations, OpenTelemetry, or via an LLM Gateway such as LiteLLM
- Based on OpenTelemetry to increase compatibility and reduce vendor lock-in

Want to see an example? Play with the [interactive demo](example-project.md).

[Watch end-to-end walkthrough](https://langfuse.com/watch-demo) of Langfuse Observability and how to integrate it with your application.

**Trace Details**

Traces allow you to track every LLM call and other relevant logic in your app.

_[Video: Inspect a trace](https://static.langfuse.com/docs-videos/trace-new-ui.mp4): Trace detail of a RAG answer with the generation selected. Hover the cost and token values in the generation header to see the cost and usage breakdowns, expand the collapsed chat history, then select the retrieval span in the tree to see the context it returned._

**Sessions**

Sessions allow you to track multi-step conversations or agentic workflows.

_[Video: Follow a conversation as a session](https://static.langfuse.com/docs-videos/overview-sessions.mp4): Trace detail of one support-chat turn. Click the “session” badge in the trace header to open the session: every turn of the conversation in one view, with the user and assistant messages in order. Click the last turn in the list on the left to jump to it._

**Timeline**

Debug latency issues by inspecting the timeline view.

_[Video: Find slow steps in the timeline](https://static.langfuse.com/docs-videos/overview-timeline.mp4): Trace detail of an agent trace. Switch from “Tree” to “Timeline” to see each step as a bar on a time axis with its duration and cost, so the slowest steps stand out. Click one of the llm.chat calls to open it, then switch back to “Tree”._

**Users**

Add your own `userId` to monitor costs and usage for each user. Optionally, create a deep link to this view in your systems.

_[Video: See traces and scores per user](https://static.langfuse.com/docs-videos/overview-users.mp4): Users list with each user's first and last event, trace count, tokens and cost. Click a user to open their page with total observations, tokens and cost, their traces, and the “Scores” tab with every score on their traces._

**Agent Graphs**

LLM agents can be visualized as a graph to illustrate the flow of complex agentic workflows.

_[Video: Switch the agent graph between aggregated and expanded](https://static.langfuse.com/changelog-videos/2026-07-13-graph-view-modes.mp4): Trace detail of an agent trace, “Graph” tab next to Tree and Timeline. In the default Aggregated mode, repeated steps collapse into one node such as “llm.chat (3/3)”; select it to see its observations. Switch the toggle to Expanded to see the run as it happened, click a tool call node, then switch back to Aggregated._

**Dashboard**

See quality, cost, and latency metrics in the dashboard to monitor your LLM application.

_[Video: Monitor traces, costs and scores on the dashboard](https://static.langfuse.com/docs-videos/overview-dashboard.mp4): Home dashboard with traces by name, model costs and scores. Change the time range from “Past 1 day” to “Past 7 days”, then scroll through observations by level, model usage and cost, user consumption, score trends and latency percentiles._

**Alerts**

Get notified over Slack, GitHub Actions, or Webhooks when a metric crosses a threshold with [alerts](observability/features/alerts.md).

  ![Alerts list showing severity, name, and tags for each alert](../assets/images/docs/monitors-list.png)

<a id="gateway"></a>
## AI Gateway

The [AI Gateway](ai-gateway/overview.md) gives your organization one endpoint for calls to your model providers. Every call is recorded in Langfuse, so you can see and control AI usage across your company.

- [Set up the gateway](ai-gateway/get-started/set-up-gateway-as-an-admin.md) for your organization (admin) or [send your first request](ai-gateway/get-started/send-your-first-request.md) (user)
- Keep provider credentials in one place and hand out per-user or service account [gateway keys](ai-gateway/features/authentication.md) instead
- Track [AI spend](ai-gateway/features/analytics.md) per user, API key, and model
- [Approve models](ai-gateway/features/models-and-providers.md) centrally so unvetted or expensive ones don't creep in
- Record each call as a [Langfuse trace](ai-gateway/features/tracing.md) that you can search, evaluate, and annotate like traces from the SDKs

**Analytics**

See what your organization spends on AI and who uses it, with cost, requests, and tokens per user, API key, and model on the [analytics](ai-gateway/features/analytics.md) page.

  ![Gateway analytics page showing total cost, requests, tokens, cost over time, and cost and requests per user](../assets/images/docs/ai-gateway/analytics.png)

**Tracing**

Every call through the gateway becomes a regular Langfuse [trace](ai-gateway/features/tracing.md). With the `FULL` ingestion mode, traces include the full input and output, so you can debug, evaluate, and annotate them.

  ![Langfuse session view of a Codex conversation recorded by the gateway, with messages, tool calls, cost, and token usage](../assets/images/docs/ai-gateway/tracing-session.png)

**Models**

Choose which [models](ai-gateway/features/models-and-providers.md) each provider connection allows, so only approved models can be called through the gateway.

  ![Connections & Models page on the Models tab with a searchable model list filtered to one connection, an API format filter, and an Enabled switch per model](../assets/images/docs/ai-gateway/models-manage.png)

**Gateway keys**

Issue user and service account [gateway keys](ai-gateway/features/authentication.md) instead of sharing provider API keys. Add metadata such as a team or cost center to attribute spend.

  ![Create gateway key dialog with the Issued as choice, name, expiration, and metadata fields](../assets/images/docs/ai-gateway/create-key.png)

<a id="prompts"></a>
## Prompt and Skill Management

[Prompt Management](prompt-and-skill-management/prompts/overview.md) lets you manage and version model-call templates. [Skill Management](prompt-and-skill-management/skills/overview.md), currently in beta, brings versioning and labels to agent instructions and supporting files. Use both to connect the instructions your application receives to its behavior in traces.

- [Get started](prompt-and-skill-management/get-started/get-started-with-prompts.md) with prompt management
- [Create and load a skill](prompt-and-skill-management/get-started/get-started-with-skills.md) for your agent
- Manage, version, and optimize your prompts throughout the development lifecycle
- Test prompts interactively in the [LLM Playground](prompt-and-skill-management/features/playground.md)
- Run [Experiments](evaluation/experiments/experiments-via-ui.md) against datasets to test new prompt versions directly within Langfuse

Want to learn more? [**Watch end-to-end walkthrough**](https://langfuse.com/watch-demo) of Langfuse Prompt Management and how to integrate it with your application.

**Create**

Create a new prompt via UI, SDKs, or API.

_[Video: Create a prompt](https://static.langfuse.com/docs-videos/prompt-create.mp4): Prompts > “New prompt”. Enter the name order-status-reply and a text prompt with the variables {{customer_name}} and {{order_id}}; Langfuse lists the detected variables below the editor. Keep “Set the production label” checked and click “Create prompt”: version 1 opens with the production and latest labels._

**Version Control**

Collaboratively version and edit prompts via UI, API, or SDKs.

_[Video: Save a new prompt version](https://static.langfuse.com/docs-videos/prompt-new-version.mp4): Prompts > support-reply > “New version”. Edit the system message, add the commit message “Confirm order numbers” and click “Save new prompt version”. The new version appears on top of the version list with its commit message and the latest label._

**Deploy**

Deploy prompts to production or any environment via labels - without any code changes.

_[Video: Promote a prompt version to production](https://static.langfuse.com/docs-videos/deploy-prompt.mp4): Prompts > qa-answer-with-context-chat with the latest version (#12) selected. Click “Add label”, tick production under “Promote to production?” and click “Save and promote to production”; the production label moves to #12. The video then selects #9 and promotes it back to production._

**Metrics**

Compare latency, cost, and evaluation metrics across different versions of your prompts.

_[Video: Compare prompt versions by metrics](https://static.langfuse.com/docs-videos/prompt-metrics.mp4): Prompts > qa-answer-with-context-chat > “Metrics” tab: one row per version with median latency, input and output tokens, cost, generation count and score columns such as accuracy and helpfulness. Switch back with the “Versions” tab._

**Test in Playground**

Instantly test your prompts in the playground.

_[Video: Open a prompt in the playground](https://static.langfuse.com/docs-videos/playground-open-prompt.mp4): Prompts > movie-critic, version 3. Click “Playground” > “Fresh playground”, fill the variables criticlevel (expert) and movie (Dune: Part Two) in the Variables panel and click “Submit” to get the model's answer in Output._

**Link with Traces**

Link prompts with traces to understand how they perform in the context of your LLM application.

_[Video: See which prompt version a generation used](https://static.langfuse.com/docs-videos/prompt-linking.mp4): Trace detail with a generation that used movie-critic v3. Click the prompt badge “movie-critic - v3” in the generation header to open the prompt, then open its “Linked Generations” tab and the “Metrics” tab with latency, cost and scores per version._

**Track Changes**

Track changes to your prompts to understand how they evolve over time.

_[Video: Compare two prompt versions](https://static.langfuse.com/docs-videos/prompt-changes.mp4): Prompts > support-reply with the latest version (#5) selected. Hover an older version in the version list and click its compare icon; the “Changes v2 → v5” dialog shows the content and config diff. Close it._

<a id="evaluation"></a>
## Evaluation

[Evaluation](evaluation/overview.md) is crucial for ensuring the quality and reliability of your LLM applications. Langfuse provides flexible evaluation tools that adapt to your specific needs, whether you're testing in development or monitoring production performance.

- [Evaluate Production Traffic](evaluation/get-started/evaluate-production-traffic.md) to score production traces continuously
- [Evaluate Experiments](evaluation/get-started/evaluate-experiments.md) to test changes on a dataset before you deploy them
- Get started with different [evaluation methods](evaluation/overview.md): LLM-as-a-judge, code evaluators, user feedback, manual labeling, or custom pipelines
- Identify issues early by running evaluations on production traces
- Create and manage [Datasets](evaluation/experiments/datasets.md) for systematic testing in development that ensure your application performs reliably across different scenarios
- Run [Experiments](evaluation/concepts.md#experiments) to systematically test your LLM application

Want to learn more? [**Watch end-to-end walkthrough**](https://langfuse.com/watch-demo) of Langfuse Evaluation and how to use it to improve your LLM application.

**Analytics**

Plot evaluation results in the Langfuse Dashboard.

_[Video: Analyze scores](https://static.langfuse.com/docs-videos/score-analytics.mp4): Scores > “Analytics”. Pick helpfulness as the first score to see its statistics, trend over time and distribution, then pick faithfulness as the second score to compare both: means, matched pairs, correlation and a side-by-side distribution._

**User Feedback**

Collect feedback from your users. Can be captured in the frontend via our Browser SDK, server-side via the SDKs or API.

_[Video: Review user feedback scores](https://static.langfuse.com/docs-videos/user-feedback-scores.mp4): Scores page. Search name:user-feedback value:<0.5 to list the thumbs-down feedback the chat widget sent through the API, with the customer's comment such as “Still charged twice.” Click a row's trace to open the conversation in a side panel._

**LLM-as-a-Judge**

Run fully managed LLM-as-a-judge evaluations on production or development traces. Can be applied to any step within your application for step-wise evaluations.

_[Video: Set up an LLM-as-a-judge evaluator](https://static.langfuse.com/docs-videos/2026-08-21-evaluator-llmaaj-setup.mp4): Evaluators > “New evaluator” > template “Classify Input Topic” (LLM-as-a-judge). Filter the sample observations to the support chatbot, map the {{input}} variable to payload.message under “Map variables to data”, run the judge on one sample to see its score and reasoning, then click “Create evaluator” and confirm the rule in the “Evaluator saved” dialog._

**Experiments**

Evaluate prompts and models on datasets directly in the user interface. No custom code is needed.

_[Video: Run a prompt experiment from the UI](https://static.langfuse.com/docs-videos/prompt-experiments.mp4): Datasets > capital-cities > “Run experiment” > “via User Interface” > Configure. Select prompt answer-question, version 3, and model gpt-4.1, keep the dataset capital-cities, skip evaluators, name the run and click “Run Experiment”. A toast confirms the experiment was triggered._

**Annotation Queue**

Baseline your evaluation workflow with human annotations via Annotation Queues.

_[Video: Create and work an annotation queue](https://static.langfuse.com/docs-videos/2025-12-19-annotation-queues.mp4): Human Annotation > “New queue”: name it “Error Analysis”, add the “First Pass” score config and click “Create queue”. In Tracing, select three traces, choose “Add to Annotation Queue” in the selection bar and pick “Error Analysis”. Open the queue with “Process queue” and annotate the first item in the Annotate panel._

**Custom Evals**

Add custom evaluation results, supports numeric, boolean and categorical values.

```bash
POST /api/public/scores
```

Add scores via Python or JS SDK.

```python filename="Example (Python)"
from langfuse import get_client

langfuse = get_client()

langfuse.create_score(
  trace_id="123",
  name="my_custom_evaluator",
  value=0.5,
)
```

## Where to start?

Setting up the full process of tracing, prompt management, evaluating production traffic to identify issues, and evaluating experiments on datasets requires some time. Most teams eventually end up with a process that looks like this:

The AI Engineering Loop:

- [Trace](https://langfuse.com/academy/tracing): traces, sessions, agents, prompts
- [Monitor](https://langfuse.com/academy/monitoring): dashboards, LLM-as-judge, feedback
- [Build datasets](https://langfuse.com/academy/datasets): datasets, features-as-tests
- [Experiment](https://langfuse.com/academy/experiments): prompts, models, code variants
- [Evaluate](https://langfuse.com/academy/evaluate): judges, custom evals, annotation

In production, trace and monitor your application, and iterate directly on what monitoring surfaces. During development, build datasets, then experiment and evaluate, iterating until a change is good enough. Deploy it, and the loop starts again with new traces.

If you're new to AI engineering, take a look at the [Academy](https://langfuse.com/academy), where you'll find conceptual guidance on how to approach AI engineering, trade-offs, and best practices. If you already know what you want, [the getting-started guides below](#quickstarts) will get you going.

Tip: let your coding agent do the setup and work with Langfuse through the [Agent Skill](api-and-data-platform/features/agent-skill.md), [CLI](api-and-data-platform/features/cli.md), or [MCP server](api-and-data-platform/features/mcp-server.md). On Langfuse Cloud, you can also ask [Halo](api-and-data-platform/features/halo.md), the Langfuse assistant, about your project data from inside the app.

<a id="quickstarts"></a>
## Quickstarts

Get up and running with Langfuse in minutes. Choose the path that best fits your current needs:

- [Integrate LLM Application/Agent Tracing](observability/get-started.md)
- [Integrate Prompt Management](prompt-and-skill-management/get-started/get-started-with-prompts.md)
- [Evaluate Production Traffic](evaluation/get-started/evaluate-production-traffic.md)
- [Evaluate Experiments](evaluation/get-started/evaluate-experiments.md)

## Why Langfuse?

- **Open source:** Fully open source with public API for custom integrations
- **Production optimized:** Designed with minimal performance overhead
- **Best-in-class SDKs:** Native SDKs for Python and JavaScript
- **Framework support:** Integrated with popular frameworks like OpenAI SDK, LangChain, and LlamaIndex
- **Multi-modal:** Support for tracing text, images and other modalities
- **Full platform:** Suite of tools for the complete LLM application development lifecycle

## Community & Contact

We actively develop Langfuse in [open source](https://langfuse.com/open-source) together with our community:

- Contribute and vote on the Langfuse [roadmap](roadmap.md).
- Ask questions on [GitHub Discussions](https://langfuse.com/gh-support) or private [support channels](https://langfuse.com/support).
- Report bugs via [GitHub Issues](https://langfuse.com/issue).
- Chat with the community on [Discord](https://langfuse.com/discord).
- Join a [community hour](https://langfuse.com/events) to talk to the team and ask questions live.
- [Why people choose Langfuse?](https://langfuse.com/why)

Langfuse evolves quickly, check out the [changelog](https://langfuse.com/changelog) for the latest updates. Subscribe to the **mailing list** to get notified about new major features:
