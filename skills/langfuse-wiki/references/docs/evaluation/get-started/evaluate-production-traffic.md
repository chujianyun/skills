# Evaluate Production Traffic

This guide walks you through evaluating production traffic in Langfuse (also called online evaluation). You can score [single observations or whole traces](../concepts.md#evaluation-targets): an LLM call or a tool call, or the trace messages of a whole trace. If you don't yet know what to evaluate, start with [Choosing what to evaluate](https://langfuse.com/academy/evaluate/choosing-what-to-evaluate). For how evaluators, scores, and rules fit together, see [Core Concepts](../concepts.md).

h2]:mt-6 [&>h2]:mb-4">

<a id="agentic-installation"></a>
## Agentic installation

Install the [Langfuse Agent Skill](https://github.com/langfuse/skills) to let your coding agent access all Langfuse features.

**Ask your coding agent**

Ask your coding agent to install the skill by pointing to the [GitHub repository](https://github.com/langfuse/skills) and instruct it to evaluate production traffic.

```txt filename="Agent instruction"
Install the Langfuse Agent Skill from github.com/langfuse/skills
and use it to evaluate production traffic for this application
with Langfuse.
```

**Langfuse MCP**

_**Requires** an MCP client that supports [MCP skills](https://modelcontextprotocol.io/extensions/skills/overview) (such as Claude Code 2.1.331 or later) and a Langfuse API key._

Connect the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md#bundled-skills) to load the bundled skill automatically:

```bash
export LANGFUSE_SECRET_KEY="sk-lf-..."
# EU region
export LANGFUSE_HOST="https://cloud.langfuse.com"
# US region: https://us.cloud.langfuse.com
# Japan region: https://jp.cloud.langfuse.com
# HIPAA region: https://hipaa.cloud.langfuse.com
# Self-hosted: your deployment URL

claude mcp add --transport http langfuse "$LANGFUSE_HOST/api/public/mcp" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY"
```

For other MCP clients, see [MCP server setup](../../api-and-data-platform/features/mcp-server.md#set-up).

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate production traffic for this application with Langfuse.
```

**Cursor plugin**

Langfuse has a [Cursor Plugin](https://cursor.com/docs/plugins) that includes the skill automatically.

  [Install Plugin in Cursor](https://cursor.com/marketplace/langfuse)

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate production traffic for this application with Langfuse.
```

**Manual installation**

Install via npm ([skills CLI](https://www.npmjs.com/package/skills)):

```bash
npx skills add langfuse/skills --skill "langfuse"
```

If you want to target a specific agent directly:

```bash
npx skills add langfuse/skills --skill "langfuse" --agent "<agent-id>"
```

**Alternatively you can manually clone the skill**

1. Clone repo somewhere stable

```bash
git clone https://github.com/langfuse/skills.git /path/to/langfuse-skills
```

2. Make sure your agent's skills dir exists

```bash
mkdir -p /path/to/<agent-skill-root>/skills
```

3. Symlink the skill folder

```bash
ln -s /path/to/langfuse-skills/skills/langfuse /path/to/<agent-skill-root>/skills/langfuse
```

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate production traffic for this application with Langfuse.
```

<a id="manual-setup"></a>
## Manual setup

This path sets up evaluators for production traffic in the Langfuse UI. You create an evaluator (how to score), test it on sample tracing data, then attach a [rule](../concepts.md#evaluators-and-rules) (which incoming observations or traces to score).

_[Video: Evaluate production traffic end to end](https://static.langfuse.com/docs-videos/2026-08-22-new-eval-experience.mp4): Evaluators > “New evaluator” > LLM-as-a-judge template “Detect Out-of-Scope Request”. Filter the sample to the support chatbot's generations, run the judge on one sample (score false with reasoning), click “Create evaluator” and, in the “Evaluator saved” dialog, reuse the configured filters as the rule for incoming observations._

### Create an evaluator

Open the [Evaluators page](https://cloud.langfuse.com/project/~/evals) and click **New evaluator**. Choose a template or create an evaluator from scratch.

  ![Evaluators page with the New evaluator button and template starting points](../../../assets/images/docs/evaluation/create-evaluator.png)

- **[LLM-as-a-Judge](../evaluation-methods/llm-as-a-judge.md) uses an LLM to score.** Use this for qualities that need language understanding, such as relevance, tone, or whether a request is out of scope. You need an [LLM connection](../../administration/llm-connections.md) first.
- **[Decision-model evaluator](../evaluation-methods/decision-model-evaluators.md) asks typed questions.** Use this for labels, rubric levels, or yes/no flags that you want on every observation or trace. You need an [LLM connection](../../administration/llm-connections.md) that serves a decision model first.
- **[Code evaluator](../evaluation-methods/code-evaluators.md) is a Python or TypeScript `evaluate` function.** Use this for deterministic checks such as JSON validity, required fields, or keyword rules.

### Test on sample tracing data

<span id="test-on-sample-observations" />

On the right, under **Evaluate**, choose **Observations** to score one operation, or **Traces** to score a whole trace. Filter to representative production data, select a sample, and run the evaluator to test and iterate until the result matches what you would expect.

  ![Testing an LLM-as-a-Judge evaluator with sample observations](../../../assets/images/docs/evaluation/test-llm-evaluator.png)

### Attach a rule to incoming traces

After you save the evaluator, create a [rule](../concepts.md#evaluators-and-rules) from the filters you used while testing, or attach the evaluator to an existing rule.

  ![Evaluator saved dialog that reuses the testing filters as a rule, with sampling and the estimated weekly cost](../../../assets/images/docs/evaluation/attach-evaluator-rule.png)

A rule defines **which** incoming observations or traces are scored: filters, sampling rate, and one or more evaluators. Review the matching volume from the past seven days. For LLM-as-a-Judge, also review the estimated cost and lower the sampling rate if needed.

A trace rule scores a trace once it stops receiving observations, after 10 minutes of inactivity by default. The wait is [configurable per project](https://langfuse.com/faq/all/trace-evaluation-not-running#idle-time).

### See scores on production traces

New matching observations and traces receive scores. Open a scored observation or trace to inspect the value and the judge's reasoning, then use [score analytics](../scores/analytics.md) or a [custom dashboard](../../metrics/features/custom-dashboards.md) to watch the metric over time.

You can also run the same evaluator on selected historical observations with [batch evaluation](../concepts.md#batch-evaluation).

_[Why is my observation-level evaluator not executing?](https://langfuse.com/faq/all/observation-eval-not-executing)_

_[Why is my trace evaluator not running?](https://langfuse.com/faq/all/trace-evaluation-not-running)_

<a id="other-ways-to-score-live-traffic"></a>
## Other ways to evaluate production traffic

Automated evaluators are the fastest way to evaluate production traffic continuously. These other methods also attach [scores](../scores/overview.md) to production traces:

| If you want to...                                           | Use                                                                                                                                            |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Review a sample of traces manually                          | [Scores via UI](../evaluation-methods/scores-via-ui.md), [annotation queues](../evaluation-methods/annotation-queues.md) |
| Capture thumbs-up/down or other feedback signals from users | [User feedback](../../observability/features/user-feedback.md)                                                                                    |
| Push scores from your own pipeline or agent                 | [Scores via API/SDK](../evaluation-methods/scores-via-api-sdk.md)                                                                       |

## Next steps

- [Read the Langfuse Academy evaluation module](https://langfuse.com/academy/evaluate) to decide what to measure and how to write evaluators you can trust
- [Set an alert](../../observability/features/alerts.md) when a score drops below a threshold
- [Analyze quality in custom dashboards](../../metrics/features/custom-dashboards.md)
