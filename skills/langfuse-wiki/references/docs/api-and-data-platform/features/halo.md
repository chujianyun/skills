# Halo

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Public Beta |

  **Self-hosted:** Halo is in public beta from version `>=v4.28.0` and
  needs an instance-wide Langfuse AI model and a worker queue consumer. See
  [self-hosted setup](https://langfuse.com/self-hosting/configuration/halo).

Halo is the Langfuse assistant for exploring your project data and taking actions in Langfuse with your approval. You can ask about traces, observations, sessions, and metrics, or ask it to create datasets, dashboards, and other resources. It brings the same Langfuse project tools available to external coding agents into the Langfuse UI.

_[Video: Introducing Halo](https://static.langfuse.com/docs-videos/halo-video-v14.mp4): Product intro with music and no narration. On the Tracing page, Halo opens as a side panel with suggestions such as “Analyze failure patterns”, “Review recent activity” and “Investigate unusual patterns”. Example prompts follow: “Look at the traces of the last 7 days. Anything interesting?”, “Set up an evaluator to capture user frustration.”, “Create a dashboard for me” and “Help me optimize the cost of my agent”. The closing screen shows that ⌘ I opens Halo._

<a id="what-you-can-do"></a>
## What you can do

For work inside Langfuse, use Halo for the same investigation and resource-management tasks you would delegate to an external agent:

| Goal                     | Example prompt                                                                |
| ------------------------ | ----------------------------------------------------------------------------- |
| Investigate your data    | "Which traces had the highest latency yesterday?"                             |
| Analyze errors at scale  | "Fetch failed observations from the last 7 days and cluster the main errors." |
| Build a resource         | "Create a dataset from last week's failed generations."                       |
| Monitor performance      | "Build a dashboard of error rate and p95 latency for the last 7 days."        |
| Navigate Langfuse        | "Open the traces table filtered to today's errors."                           |
| Learn how Langfuse works | "How do I set up an evaluator?"                                               |

- [Optimize costs](https://static.langfuse.com/docs-videos/halo-cost-optimization.mp4): Halo breaks down the last 30 days of spend by workflow and returns a table of savings opportunities with estimated savings, effort, and quality risk, plus a suggested order.
- [Create a dashboard](https://static.langfuse.com/docs-videos/halo-create-dashboard.mp4): Halo reads the project's traces and scores, asks once for approval to create widgets, and builds a dashboard with cost, conversations, quality signals, latency, errors by step, and tool usage.
- [Get started with evaluations](https://static.langfuse.com/docs-videos/halo-get-started-with-evals.mp4): Halo asks two setup questions, checks existing scores and observations, and recommends quality signals to track, split into Langfuse evaluators and application code.
- [Investigate and fix a regression](https://static.langfuse.com/docs-videos/halo-walkthrough-boris.mp4): Halo traces rising user disagreement to a stale production prompt, tests a newer prompt version against the disputed traces, and promotes it to production after approval.

<a id="dashboards"></a>
## Create and maintain dashboards

Ask Halo from the side panel, or directly inside **New dashboard** and **Add widget**, to build a dashboard around a question such as cost per trace over time, error rate, or score pass rate. Halo inspects your project's fields, combines filtered queries with formulas, adds Markdown notes, and waits for your approval before saving.

Ask Halo to update an existing dashboard whenever observation names, metadata, or instrumentation change, or when a new metadata value needs its own filtered series. Name the dashboard and what changed so it can update the affected filters and formulas. See [Custom dashboards](../../metrics/features/custom-dashboards.md#ai) for an example prompt and [fields without a breakdown](../../metrics/features/custom-dashboards.md#fields-without-a-breakdown).

<a id="how-it-works"></a>
## How it works

Halo uses the same [Langfuse MCP server](mcp-server.md) project tools that external agents can connect to, together with documentation search and sandboxed code execution. The in-app experience adds your current UI context (the trace, observation, session, or dashboard you are viewing, plus your name, browser language, and timezone), background execution, notifications, and approvals in Langfuse.

It can:

- Query traces, observations, sessions, and metrics.
- Process large observation sets with code in a sandbox.
- Create or update datasets, dashboards, widgets, prompts, and score configs.
- Link you directly to filtered views and relevant pages in Langfuse.

<a id="approvals"></a>
### Action approvals

Halo pauses for your approval before changing data or configuration. **Always approve** lets a tool run without asking again in the current conversation. Halo is limited to your existing permissions in the current project. Approval does not grant additional access.

<a id="background-runs"></a>
### Background runs

Runs continue independently of your browser, so you can keep using Langfuse or start another conversation.

<a id="conversation-history"></a>
### Conversation history

Halo conversations are saved per user and project so you can return to previous conversations.

Conversations follow the project's [data retention policy](../../administration/data-retention.md#halo-conversations), measured from each conversation's last update. When an expired conversation is deleted, its runs and events are deleted too. Cleanup waits for unfinished runs and credential cleanup, so deletion is not immediate at expiration. Disabling Halo does not pause retention.

<a id="data-privacy-and-security"></a>
## Data privacy and security

Halo follows the same data handling model as other [Langfuse AI features](https://langfuse.com/security/ai-features):

- On Langfuse Cloud, model requests use Langfuse-managed Amazon Bedrock in your [Langfuse data region](https://langfuse.com/security/data-regions). On self-hosted deployments, requests use the instance Langfuse AI model you configure.
- Access is scoped to the signed-in user and current project.
- AI feature tracing for product and service improvement can be enabled or disabled separately by organization admins and owners.

<a id="limitations"></a>
## Limitations

Halo can misunderstand a question or return incomplete results. Verify important answers and review proposed actions before approving them.

<a id="feedback"></a>
## Feedback

You can submit thumbs-up or thumbs-down feedback on Halo responses. If AI feature tracing is enabled, feedback may be used for product and service improvement. You can also share your thoughts in our [feedback discussion](https://github.com/orgs/langfuse/discussions/14196).

<a id="related-resources"></a>
## Related resources

- [Self-hosted Halo setup](https://langfuse.com/self-hosting/configuration/halo)
- [AI Feature Security](https://langfuse.com/security/ai-features)
- [Langfuse MCP Server](mcp-server.md)
- [Langfuse Agent Skill](agent-skill.md)
- [Halo announcement](https://langfuse.com/changelog/2026-06-19-langfuse-assistant-public-beta)
- [Share Halo feedback](https://github.com/orgs/langfuse/discussions/14196)
