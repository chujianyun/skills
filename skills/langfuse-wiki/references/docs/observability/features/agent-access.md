# Agentic access to observability

AI agents can investigate production behavior directly in Langfuse. There are different ways for agents to access your data:

## Choose an access method

| Agent capabilities                         | Recommended access                                                                                                                                                                                                                    |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Can install tools and run shell commands   | Install the [Langfuse Agent Skill](../../api-and-data-platform/features/agent-skill.md). It teaches the agent Langfuse workflows and uses the [Langfuse CLI](../../api-and-data-platform/features/cli.md) to query and update project data. |
| Cannot install tools or run shell commands | Connect the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md) to expose Langfuse operations as tools and [bundled skills](../../api-and-data-platform/features/mcp-server.md#bundled-skills).                       |
| Runs as part of a script or CI/CD pipeline | Use the [Langfuse CLI](../../api-and-data-platform/features/cli.md) directly or call the [Public API](../../api-and-data-platform/features/public-api.md).                                                                                  |

## Example workflows

Ask your agent to:

- Find observations with errors or high latency in a specific environment
- Compare token usage, cost, or latency across models and releases
- List the most common [Issues topics](topics.md#api) and inspect traces in one of them
- Add a comment or score to record the outcome of an investigation

## Work across Langfuse

Agents can also [manage prompts](../../prompt-and-skill-management/more/agent-access.md) and [run evaluation workflows](../../evaluation/more/agent-access.md) in Langfuse.

## Related guides and blog posts

- [Headless Langfuse from your coding agent](https://langfuse.com/guides/videos/headless-langfuse) — Instrument an application, analyze production traces, build a dataset, and run evaluations without leaving your coding agent.
- [How we use agents to review production infrastructure](https://langfuse.com/blog/2026-06-05-agentic-setup-for-operational-work) — See how repo-owned skills, MCP servers, and queryable production data support recurring engineering reviews.
