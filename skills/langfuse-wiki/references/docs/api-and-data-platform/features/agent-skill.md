# Langfuse Agent Skill

The Langfuse agent skill helps AI coding agents use Langfuse effectively. It follows the open [Agent Skills](https://github.com/anthropics/skills) standard and works with Claude Code, Cursor, Windsurf, and other compatible agents. The skill is open source on [GitHub](https://github.com/langfuse/skills) and bundled with the [Langfuse MCP server](mcp-server.md#bundled-skills).

<a id="why-use-it"></a>
## Why use it

Coding agents produce significantly better results with the skill installed, because they are conditioned to follow best practices. A coding agent with access to the skill has an opinionated view on what good looks like, based on Langfuse's knowledge.

The skill is a self-contained folder with a `SKILL.md` entrypoint describing general rules and instructions on using documentation, plus reference docs for specific workflows that are filled with specific best practices:

```text
├── SKILL.md
└── references/
    ├── cli.md
    ├── instrumentation.md
    ├── prompt-migration.md
    └── ...
```

The skill uses a progressive disclosure model: the frontmatter is always loaded into the agent's context so it knows when the skill is relevant, but the full instructions and reference docs are only loaded on demand. This keeps context usage low while giving agents access to specialized knowledge.

<a id="install"></a>
## Install

Install the [Langfuse Agent Skill](https://github.com/langfuse/skills) to let your coding agent access all Langfuse features.

**Ask your coding agent**

Ask your coding agent to install the skill by pointing to the [GitHub repository](https://github.com/langfuse/skills).

```txt filename="Agent instruction"
"Install the Langfuse Agent Skill from github.com/langfuse/skills."
```

**Langfuse MCP**

_**Requires** an MCP client that supports [MCP skills](https://modelcontextprotocol.io/extensions/skills/overview) (such as Claude Code 2.1.331 or later) and a Langfuse API key._

Connect the [Langfuse MCP server](mcp-server.md#bundled-skills) to load the bundled skill automatically:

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

For other MCP clients, see [MCP server setup](mcp-server.md#set-up).

**Cursor plugin**

Langfuse has a [Cursor Plugin](https://cursor.com/docs/plugins) that includes the skill automatically.

  [Install Plugin in Cursor](https://cursor.com/marketplace/langfuse)

**Manual installation**

Install via npm ([skills CLI](https://www.npmjs.com/package/skills)):

```bash
npx skills add langfuse/skills --skill "langfuse"
```

If you want to target a specific agent directly:

```bash
npx skills add langfuse/skills --skill "langfuse" --agent "<agent-id>"
```

<details>
<summary>Alternatively you can manually clone the skill</summary>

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

</details>

Once installed, you can prompt your agent with what you want to do. A couple of examples:

- _Show me the last 10 traces with a score below 0.5_
- _Create a dataset called "edge-cases" and add these 3 items to it_
- _Migrate the system prompt in src/agent.ts to Langfuse prompt management_

<a id="resources"></a>
## Resources

- [Langfuse for Agents](https://langfuse.com/agents) — overview of the skill, CLI, and MCP server for coding agents
- [Langfuse Skills on GitHub](https://github.com/langfuse/skills)
- [Langfuse CLI](cli.md) — the CLI the skill uses under the hood
- [MCP Server](mcp-server.md) — protocol-based access for agents, with bundled Langfuse skills
- [Making Agents fall in love with Langfuse](https://langfuse.com/blog/2026-02-13-will-you-be-my-cli) — the full story behind the skill, CLI, and agent platform
- [Using Agent Skills to Improve your Prompts](https://langfuse.com/blog/2026-02-16-prompt-improvement-claude-skills)
- [Evaluating AI Agent Skills](https://langfuse.com/blog/2026-02-26-evaluate-ai-agent-skills)
