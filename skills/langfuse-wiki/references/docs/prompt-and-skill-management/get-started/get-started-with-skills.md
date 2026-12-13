# Get Started with Skill Management

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4.73.0+ |

This guide walks you through creating and using a skill with Langfuse. If you're looking to understand what skill management is and why it matters, check out the [Skill Management Overview](../skills/overview.md) first. For details on how skills are structured in Langfuse and how it works in the background, see [Core Concepts](../concepts.md).

**_Looking to manage prompts instead?_** _Follow the [Get Started with Prompt Management guide](get-started-with-prompts.md)._

h2]:mt-6 [&>h2]:mb-4">

<a id="agentic-installation"></a>
## Agentic installation

Install the [Langfuse Agent Skill](https://github.com/langfuse/skills) to let your coding agent access all Langfuse features.

**Ask your coding agent**

Ask your coding agent to install the skill by pointing to the [GitHub repository](https://github.com/langfuse/skills) and instruct it to get started with Skill Management.

```txt filename="Agent instruction"
Install the Langfuse Agent Skill from github.com/langfuse/skills
and use it to create and publish a skill for this application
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
Create and publish a skill for this application with Langfuse.
```

**Cursor plugin**

Langfuse has a [Cursor Plugin](https://cursor.com/docs/plugins) that includes the skill automatically.

  [Install Plugin in Cursor](https://cursor.com/marketplace/langfuse)

Then prompt your agent:

```txt filename="Agent instruction"
Create and publish a skill for this application with Langfuse.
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
Create and publish a skill for this application with Langfuse.
```

<a id="manual-installation"></a>
## Manual installation

This guide helps you get started with Langfuse Skill Management manually.

<a id="get-api-keys"></a>
### Get API keys

1.  [Create Langfuse account](https://langfuse.com/cloud) or [self-host Langfuse](https://langfuse.com/self-hosting).
2.  Create new API credentials in the project settings.

For the CLI and API examples, export your project credentials and Langfuse URL:

```bash
export LANGFUSE_PUBLIC_KEY="<your-project-id>"
export LANGFUSE_SECRET_KEY="sk-lf-..."
export LANGFUSE_BASE_URL="https://cloud.langfuse.com"
```

<a id="create-a-skill"></a>
### Create a skill

**UI**

1. Open **Skills → New skill → Create from scratch**.
2. Add your instructions to `SKILL.md`, including the required `name` and `description` frontmatter.
3. Click **Publish**, then confirm with **Create skill**.
4. Open **Labels** on the saved version, select `production`, and click **Save and promote to production**.

_[Video: Create and version a skill](https://static.langfuse.com/docs-videos/skill-management.mp4): Skills page. Click “New skill”, replace the SKILL.md template with the refund rules and click “Publish”; add a version note and click “Create skill”. Then click “Edit”, change 30 days to 45 days, click “Publish” and review the file diff before “Create version”. The Versions list shows both versions._

**CLI**

Install the CLI:

```bash
npm install -g @langfuse/cli
mkdir -p skill_name
```

Save your skill locally, for example as `skill_name/SKILL.md`. Publish the folder and assign `production`:

```bash
langfuse skills push ./skill_name --label production
```

The command prints the saved version. See [version control](../features/skill-version-control.md) for API publishing and label management.

**Python SDK**

Create a version from `SKILL.md` and assign the `production` label:

```python
from langfuse import Langfuse
from langfuse.api.skills import SkillVersionFileInput

langfuse = Langfuse()
skill = langfuse.api.skills.create_version(files=[
    SkillVersionFileInput(path="SKILL.md", content="""---
name: skill_name
description: Describe when to use this skill.
---
Instructions for the agent.
"""),
])
langfuse.api.skills.set_labels(skill.name, skill.version, labels=["production"])
```

**JS/TS SDK**

Create a version from `SKILL.md` and assign the `production` label:

```typescript
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();
const skill = await langfuse.api.skills.createVersion({
  files: [{
    path: "SKILL.md",
    content: `---
name: skill_name
description: Describe when to use this skill.
---
Instructions for the agent.
`,
  }],
});
await langfuse.api.skills.setLabels(skill.name, skill.version, {
  labels: ["production"],
});
```

**API**

Send `SKILL.md` to create a version:

```bash
curl --request POST "$LANGFUSE_BASE_URL/api/public/skills" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  --header "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "files": [{
      "path": "SKILL.md",
      "content": "---\nname: skill_name\ndescription: Describe when to use this skill.\n---\nInstructions for the agent."
    }]
  }'
```

Set `SKILL_VERSION` to the response's `version`, then assign `production` so the loading examples below can retrieve it:

```bash
curl --request PATCH \
  "$LANGFUSE_BASE_URL/api/public/skills/skill_name/versions/$SKILL_VERSION" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  --header "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  --header "Content-Type: application/json" \
  --data '{"labels":["production"]}'
```

See the [Skills API reference](https://api.reference.langfuse.com/#tag/skills) for request and response fields.

<a id="load-your-skill"></a>
### Use your skill

Install skill folders for an agent that reads files from disk, or fetch file contents with an SDK or the REST API. Pass the fetched instructions and supporting files to your agent's skill loader.

**CLI**

<a id="cli-install"></a>
#### Install with the CLI

Install the CLI, then download the version labeled `production`:

```bash
npm install -g @langfuse/cli
langfuse skills install skill_name --label production
```

The CLI writes files to `.agents/skills/skill_name/` by default. Configure your agent to read that directory. Installation alone does not make the model use the skill.

In the UI, **Use skill → Install with CLI → Configure install command** builds a command for one skill, a tag, or all project skills. Choose a label or version and an installation directory, then copy the command or setup prompt for your coding agent.

To pin a version or install a group of skills:

```bash
langfuse skills install skill_name --version 2
langfuse skills install --tag tag
```

Keep the `langfuse-skills.lock` file reported by the CLI to restore the resolved versions. The CLI looks for it in the installation directory, then the working directory. See the [CLI reference](https://github.com/langfuse/langfuse-cli#readme) for directory and lockfile options.

<a id="restore-or-update"></a>
##### Restore or update

```bash
langfuse skills install
langfuse skills update
```

`install` without arguments restores locked versions. `update` updates already locked skills to the versions assigned to their saved labels; exact version pins stay fixed. Run `install --tag tag` or `install --all` again to include newly added skills.

**Python SDK**

<a id="python-sdk"></a>
#### Fetch with the Python SDK

Fetch the version labeled `production` with its file contents:

```python
from langfuse import Langfuse

langfuse = Langfuse()
skill = langfuse.api.skills.get(
    "skill_name", label="production", include_content=True,
)
instructions = next(file.content for file in skill.files if file.path == "SKILL.md")
if instructions is None:
    raise ValueError("Skill instructions were not returned")
print(instructions)
```

Each entry in `skill.files` includes a `path` and `content`. Use the same response to read supporting files from this version.

**JS/TS SDK**

<a id="javascript-sdk"></a>
#### Fetch with the JavaScript/TypeScript SDK

Fetch the version labeled `production` with its file contents:

```typescript
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();
const skill = await langfuse.api.skills.get("skill_name", {
  label: "production",
  includeContent: true,
});
const instructions = skill.files.find((file) => file.path === "SKILL.md")?.content;
if (instructions === undefined) throw new Error("Skill instructions were not returned");
console.log(instructions);
```

Each entry in `skill.files` includes a `path` and `content`. Use the same response to read supporting files from this version.

**API**

<a id="api-fetch"></a>
#### Fetch through the API

Fetch the version labeled `production` with its file contents:

```bash
curl --get "$LANGFUSE_BASE_URL/api/public/skills/skill_name" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  --header "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  --data-urlencode "label=production" \
  --data-urlencode "includeContent=true"
```

The response includes the skill's `name`, `version`, and `files`. Each file has a `path`, `sha256Hash`, and `content`. Read `SKILL.md` for the instructions and other files as your agent needs them. See the [Skills API reference](https://api.reference.langfuse.com/#tag/skills) for request and response fields.

**Fetch files on demand**

<a id="resolve-the-version"></a>
##### Resolve the version

Omit `includeContent` to fetch a manifest without file contents:

```bash
curl --get "$LANGFUSE_BASE_URL/api/public/skills/skill_name" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  --header "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  --data-urlencode "label=production"
```

<a id="read-a-file"></a>
##### Read a file

Set `SKILL_FILE_HASH` to a file's `sha256Hash` from the manifest. Use `--data-urlencode` to encode the base64 hash correctly:

```bash
curl --get "$LANGFUSE_BASE_URL/api/public/skills/files/content" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  --header "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  --data-urlencode "sha256Hashes=$SKILL_FILE_HASH"
```

The response's `data` array contains `{ sha256Hash, content }` objects. Match results to manifest files by hash. Send up to 50 unique hashes as a comma-separated `sha256Hashes` value to fetch several files. Cache content by hash to reuse it across requests.

For SDK and API requests, pass `version` instead of `label` to select a fixed version. Omitting both selects `production`. Keep the resolved version fixed during a run so instructions and supporting files come from the same revision.

## Not seeing what you expected?

- [What are the Skill Management limits and how do I troubleshoot issues?](https://langfuse.com/faq/all/skill-management-limits-and-troubleshooting)

[Ask another question](../../ask-ai.md)

<a id="next-steps"></a>
## Next steps

Now that you've created and loaded your first skill, here are a few things we recommend next to make the most of Langfuse Skill Management:

- [Publish a revision and promote it with labels](../features/skill-version-control.md).
- [Trace available skills and loaded files](../features/skill-link-to-traces.md).
- [Troubleshoot missing skills or failed uploads](https://langfuse.com/faq/all/skill-management-limits-and-troubleshooting).
