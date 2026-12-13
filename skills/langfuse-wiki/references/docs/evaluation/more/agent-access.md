# Agentic access to evaluation

AI agents can help investigate quality issues and operate evaluation workflows in Langfuse. There are different ways for agents to access your data:

## Choose an access method

| Agent capabilities                         | Recommended access                                                                                                                                                                                                                    |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Can install tools and run shell commands   | Install the [Langfuse Agent Skill](../../api-and-data-platform/features/agent-skill.md). It teaches the agent Langfuse workflows and uses the [Langfuse CLI](../../api-and-data-platform/features/cli.md) to query and update project data. |
| Cannot install tools or run shell commands | Connect the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md) to expose Langfuse operations as tools and [bundled skills](../../api-and-data-platform/features/mcp-server.md#bundled-skills).                       |
| Runs as part of a script or CI/CD pipeline | Use the [Langfuse CLI](../../api-and-data-platform/features/cli.md) directly or call the [Public API](../../api-and-data-platform/features/public-api.md).                                                                                  |

For application testing, start with [Evaluate Experiments](../get-started/evaluate-experiments.md), then [compare experiments](../experiments/compare-experiments.md) and [add a CI gate](../experiments/experiments-in-ci-cd.md). These examples reuse application functions and graders in Python or TypeScript.

## Example workflows

Ask your agent to:

- Find low-scoring observations and add representative examples to a dataset
- Create or update score configurations and record scores
- Review experiment results and identify regressions
- Set up evaluators and evaluation rules for observations or whole traces
- Create and manage annotation queues for human review

## Work across Langfuse

Agents can also [investigate production behavior](../../observability/features/agent-access.md) and [manage prompts](../../prompt-and-skill-management/more/agent-access.md) in Langfuse.

## Related guides and blog posts

- [Calibrate LLM-as-a-judge with the Langfuse skill](https://langfuse.com/guides/llm-as-a-judge-calibration-skill) — Use an agent-guided workflow to compare an evaluator with human labels and improve its prompt.
- [Evaluating AI Agent Skills](https://langfuse.com/blog/2026-02-26-evaluate-ai-agent-skills) — See how Langfuse datasets, tracing, and an agent SDK can be used to iteratively evaluate and improve a skill.
- [Headless Langfuse from your coding agent](https://langfuse.com/guides/videos/headless-langfuse) — Analyze production traces, build a dataset, and configure evaluations without leaving your coding agent.
