# Langfuse roadmap

Langfuse is [open source](https://langfuse.com/open-source), and we want to be transparent about where the project is going. This page summarizes the product areas we are currently investing in.

  This roadmap is directional, not a commitment to ship individual features or
  dates. Priorities may evolve as we learn from users and the community.

Each quarter, we host a Langfuse town hall to demo new features and discuss what's next. Watch the latest recording below or [subscribe to our event calendar](https://langfuse.com/events) for updates on the next one.

[Langfuse Town Hall: AI Gateway Launch, Topics Preview, New Evals and Roadmap](https://www.youtube-nocookie.com/embed/1PxJrd6NFck?rel=0)

<a id="roadmap"></a>
## 🚧 In progress and coming next

### New capabilities

- **General availability of the [AI Gateway](ai-gateway/overview.md)**
  - Broaden model and provider support.
  - Provision users via SCIM.
  - Expand coding-agent spend controls with per-user and per-team model access.
- **[Halo](api-and-data-platform/features/halo.md) improvements**
  - Help users complete workflows such as LLM-as-a-judge calibration with more capable sandbox tools.
  - Introduce Halo loops to automate recurring workflows.
  - Introduce Halo reports and apps to build custom views on top of your Langfuse data.
- **MCP server improvements**
  - Add OAuth authentication to the MCP server so it can respect user-level permissions.
  - Improve reliability and expose more opinionated tools to help agents perform better.
- **Agent view**
  - Provide one overview page for each agent observed with Langfuse.
- **Evaluation**
  - Evaluate complete agent interactions with multi-span, session, and trajectory evaluations, using the observations-first data model.
  - Add native support for the Harbor framework to run evaluations and experiments in sandboxed environments.
  - Add semantic value ranges to evaluation scores so results are easier to interpret.
- **Security and authentication improvements**
  - Add granular permissions to API keys, including gateway-specific access.
  - Support user-owned and service-account API keys.
  - Add organization-level API keys that can write across multiple projects.
  - Support custom user roles.
  - Restrict an organization to your email domain and automatically invite new teammates.
- **Usage visibility and cost controls**
  - Break down Langfuse usage by project, environment, and span name for organization admins.
  - Control ingestion with server-side filters, sampling, usage limits, and data masking (including PII) before data is stored.
- **Data platform**
  - Expose the query builder via API and MCP to run flexible metrics queries against your Langfuse data, programmatically or from coding agents.
  - Speed up metadata analytics with performant group-bys and aggregations.
- **UI/UX**
  - Continued improvements to the new unified UI.
  - UI accessibility.

### Self-hosting improvements

- Batch more S3 ingestion events to reduce cost.
- Move ingestion work to Rust in stages to reduce latency and cost.
- Make sure all new features are available self-hosted and across cloud providers.

<a id="releases"></a>
## ✅ Recently released

The 10 most recent [changelog](https://langfuse.com/changelog) updates:

- [Set up trace evaluations via API and MCP](https://langfuse.com/changelog/2026-12-10-trace-evaluations-api-mcp) (Dec 10, 2026)
- [More powerful dashboards](https://langfuse.com/changelog/2026-12-09-dashboard-widgets-and-agents) (Dec 9, 2026)
- [Use one API key across all your projects](https://langfuse.com/changelog/2026-12-09-organization-api-keys-across-projects) (Dec 9, 2026)
- [Route AI Gateway traffic with virtual models](https://langfuse.com/changelog/2026-12-08-ai-gateway-virtual-models) (Dec 8, 2026)
- [Limit reasoning effort and fast mode in AI Gateway policies](https://langfuse.com/changelog/2026-12-07-ai-gateway-policy-request-options) (Dec 7, 2026)
- [Provision users and groups from Microsoft Entra ID](https://langfuse.com/changelog/2026-12-07-scim-entra-id) (Dec 7, 2026)
- [Control AI Gateway model access with policies](https://langfuse.com/changelog/2026-12-04-ai-gateway-model-access-policies) (Dec 4, 2026)
- [Evaluate your agent execution at the trace level](https://langfuse.com/changelog/2026-12-04-trace-evaluations-beta) (Dec 4, 2026)
- [Set AI Gateway budgets and guardrails for groups](https://langfuse.com/changelog/2026-12-03-ai-gateway-group-budgets-and-guardrails) (Dec 3, 2026)
- [Render Langfuse charts in chat via MCP Apps](https://langfuse.com/changelog/2026-12-02-mcp-apps-widgets) (Dec 2, 2026)

<a id="feedback"></a>
## Shape the roadmap

Your feedback helps us decide what to prioritize:

- Suggest a [feature or improvement](https://langfuse.com/ideas), or vote on ideas from other users.
- Report a [bug](https://langfuse.com/new-issue).
- Discuss your use case with the community on [Discord](https://langfuse.com/discord).
- Join a [community hour](https://langfuse.com/events) to talk with the Langfuse team.
