# Langfuse 文档索引

本文件由 `scripts/sync_wiki_docs.py` 生成。日常问答优先运行 `scripts/search_docs.py`，需要浏览主题结构时再读取本索引。

- 来源：<https://langfuse.com/docs>
- 文档数：135

## 顶层目录

- `(root)`：9 篇
- `administration`：10 篇
- `ai-gateway`：13 篇
- `api-and-data-platform`：9 篇
- `evaluation`：22 篇
- `metrics`：3 篇
- `observability`：45 篇
- `prompt-and-skill-management`：24 篇

## 目录树

```text
docs/
├── administration
│   ├── access-control-rbac.md
│   ├── audit-logs.md
│   ├── authentication-and-sso.md
│   ├── billable-units.md
│   ├── data-deletion.md
│   ├── data-retention.md
│   ├── llm-connections.md
│   ├── scim-and-org-api.md
│   ├── spend-alerts.md
│   └── troubleshooting-and-faq.md
├── ai-gateway
│   ├── features
│   │   ├── analytics.md
│   │   ├── authentication.md
│   │   ├── budgets.md
│   │   ├── guardrails.md
│   │   ├── models-and-providers.md
│   │   ├── rest-api.md
│   │   ├── tracing.md
│   │   └── virtual-models.md
│   ├── get-started
│   │   ├── send-your-first-request.md
│   │   └── set-up-gateway-as-an-admin.md
│   ├── concepts.md
│   ├── overview.md
│   └── troubleshooting-and-faq.md
├── api-and-data-platform
│   ├── features
│   │   ├── agent-skill.md
│   │   ├── cli.md
│   │   ├── export-from-ui.md
│   │   ├── export-to-blob-storage.md
│   │   ├── halo.md
│   │   ├── mcp-server.md
│   │   ├── public-api.md
│   │   └── query-via-sdks.md
│   └── overview.md
├── evaluation
│   ├── evaluation-methods
│   │   ├── annotation-queues.md
│   │   ├── code-evaluators.md
│   │   ├── decision-model-evaluators.md
│   │   ├── llm-as-a-judge.md
│   │   ├── scores-via-api-sdk.md
│   │   └── scores-via-ui.md
│   ├── experiments
│   │   ├── compare-experiments.md
│   │   ├── data-model.md
│   │   ├── datasets.md
│   │   ├── experiments-in-ci-cd.md
│   │   ├── experiments-via-opentelemetry.md
│   │   ├── experiments-via-sdk.md
│   │   └── experiments-via-ui.md
│   ├── get-started
│   │   ├── evaluate-experiments.md
│   │   └── evaluate-production-traffic.md
│   ├── more
│   │   ├── agent-access.md
│   │   └── troubleshooting-and-faq.md
│   ├── scores
│   │   ├── analytics.md
│   │   ├── data-model.md
│   │   └── overview.md
│   ├── concepts.md
│   └── overview.md
├── metrics
│   ├── features
│   │   ├── custom-dashboards.md
│   │   └── metrics-api.md
│   └── overview.md
├── observability
│   ├── features
│   │   ├── agent-access.md
│   │   ├── agent-graphs.md
│   │   ├── alerts.md
│   │   ├── chart-any-table.md
│   │   ├── comments.md
│   │   ├── corrections.md
│   │   ├── environments.md
│   │   ├── event-queuing-batching.md
│   │   ├── filter-search-bar.md
│   │   ├── full-text-search.md
│   │   ├── log-levels.md
│   │   ├── masking.md
│   │   ├── mcp-tracing.md
│   │   ├── messages.md
│   │   ├── metadata.md
│   │   ├── multi-modality.md
│   │   ├── observation-types.md
│   │   ├── pulse.md
│   │   ├── releases-and-versioning.md
│   │   ├── sampling.md
│   │   ├── sessions.md
│   │   ├── tags.md
│   │   ├── token-and-cost-tracking.md
│   │   ├── topics.md
│   │   ├── trace-ids-and-distributed-tracing.md
│   │   ├── trace-urls.md
│   │   ├── user-feedback.md
│   │   ├── user-tracking.md
│   │   └── web-callouts.md
│   ├── sdks
│   │   ├── upgrade-path
│   │   │   ├── index.md
│   │   │   ├── js-ts-v3-to-v4.md
│   │   │   ├── js-ts-v4-to-v5.md
│   │   │   ├── js-ts-v5-to-v6.md
│   │   │   ├── python-v2-to-v3.md
│   │   │   ├── python-v3-to-v4.md
│   │   │   └── python-v4-to-v5.md
│   │   ├── advanced-features.md
│   │   ├── instrumentation.md
│   │   ├── overview.md
│   │   └── troubleshooting-and-faq.md
│   ├── best-practices.md
│   ├── concepts.md
│   ├── get-started.md
│   ├── overview.md
│   └── troubleshooting-and-faq.md
├── prompt-and-skill-management
│   ├── features
│   │   ├── a-b-testing.md
│   │   ├── caching.md
│   │   ├── composability.md
│   │   ├── config.md
│   │   ├── folders.md
│   │   ├── github-integration.md
│   │   ├── guaranteed-availability.md
│   │   ├── message-placeholders.md
│   │   ├── n8n-node.md
│   │   ├── playground.md
│   │   ├── prompt-link-to-traces.md
│   │   ├── prompt-version-control.md
│   │   ├── skill-link-to-traces.md
│   │   ├── skill-version-control.md
│   │   ├── variables.md
│   │   └── webhooks.md
│   ├── get-started
│   │   ├── get-started-with-prompts.md
│   │   └── get-started-with-skills.md
│   ├── more
│   │   ├── agent-access.md
│   │   └── troubleshooting-and-faq.md
│   ├── prompts
│   │   └── overview.md
│   ├── skills
│   │   └── overview.md
│   ├── concepts.md
│   └── overview.md
├── ask-ai.md
├── example-project.md
├── glossary.md
├── index.md
├── langfuse-docs-mcp-server.md
├── local-development.md
├── roadmap.md
├── security-and-guardrails.md
└── versions-and-compatibility.md
```

## 全部文档

| 路径 | 标题 | 摘要 / 关键词 | 来源 |
|---|---|---|---|
| `administration/access-control-rbac.md` | Access Control (RBAC) | Langfuse offers extensive RBAC capabilities to manage project sharing and permissions across different organizations and projects.；Access Control (RBAC), Administration, rbac | [原文](<https://langfuse.com/docs/administration/rbac>) |
| `administration/audit-logs.md` | Audit Logs | Comprehensive audit logging in Langfuse tracks all system activities with detailed state capture and user attribution, and can record who read traces, observations, scores, sessions and experiments, for enterprise security and compliance requirements.；Administration, Audit Logs, audit-logs | [原文](<https://langfuse.com/docs/administration/audit-logs>) |
| `administration/authentication-and-sso.md` | Authentication & SSO | Overview of Single Sign-On (SSO) methods in Langfuse；Administration, Authentication & SSO, authentication-and-sso | [原文](<https://langfuse.com/docs/administration/authentication-and-sso>) |
| `administration/billable-units.md` | Billable Units | Learn how billable units are calculated and monitor usage across your organization and within individual projects.；Administration, Billable Units, billable-units | [原文](<https://langfuse.com/docs/administration/billable-units>) |
| `administration/data-deletion.md` | Data Deletion | Delete data from Langfuse；Administration, Data Deletion, data-deletion | [原文](<https://langfuse.com/docs/administration/data-deletion>) |
| `administration/data-retention.md` | Data Retention | Configure project data retention and understand what happens to traces, Halo conversations, audit logs, dataset items, experiment results, and media.；Administration, Data Retention, data-retention | [原文](<https://langfuse.com/docs/administration/data-retention>) |
| `administration/llm-connections.md` | LLM Connections | Configure model provider connections for the Playground, LLM-as-a-Judge evaluations, and Topics.；Administration, LLM Connections, llm-connection | [原文](<https://langfuse.com/docs/administration/llm-connection>) |
| `administration/scim-and-org-api.md` | SCIM and Org API | Langfuse is open and meant to be extended via custom workflows and integrations. You can use these endpoints to automate project and user management on your Langfuse organization.；Administration, SCIM and Org API, scim-and-org-api | [原文](<https://langfuse.com/docs/administration/scim-and-org-api>) |
| `administration/spend-alerts.md` | Spend Alerts | Get notified when your organization's spend exceeds predefined monetary thresholds to better manage your Langfuse Cloud costs.；Administration, Spend Alerts, spend-alerts | [原文](<https://langfuse.com/docs/administration/spend-alerts>) |
| `administration/troubleshooting-and-faq.md` | Troubleshooting and FAQ | Troubleshooting and FAQ for administering Langfuse.；Administration, Troubleshooting and FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/administration/troubleshooting-and-faq>) |
| `ai-gateway/concepts.md` | Concepts | How the Langfuse AI Gateway routes model calls, which keys and connections are involved, and how each call becomes a Langfuse trace.；AI Gateway, Concepts, concepts | [原文](<https://langfuse.com/docs/gateway/concepts>) |
| `ai-gateway/features/analytics.md` | Analytics | Track cost, requests, and tokens of the Langfuse AI Gateway per user, API key, and model, and build your own dashboards in the gateway's ingestion project.；AI Gateway, Analytics, Features, analytics | [原文](<https://langfuse.com/docs/gateway/features/analytics>) |
| `ai-gateway/features/authentication.md` | Authentication | Gateway API keys authenticate clients to the Langfuse AI Gateway. User keys vs. service account keys, who can create them, and how they set the trace user.；AI Gateway, Authentication, Features, api-keys | [原文](<https://langfuse.com/docs/gateway/features/api-keys>) |
| `ai-gateway/features/budgets.md` | Budgets | Cap what each gateway key, user, group, and the whole organization can spend on the Langfuse AI Gateway. Requests are rejected once a budget is reached.；AI Gateway, Budgets, Features, budgets | [原文](<https://langfuse.com/docs/gateway/features/budgets>) |
| `ai-gateway/features/guardrails.md` | Guardrails | Block, redact, or log PII, secrets, prompt injection, and harmful content with built-in rules, external providers, or decision models across AI Gateway requests and responses.；AI Gateway, Features, Guardrails, guardrails | [原文](<https://langfuse.com/docs/gateway/features/guardrails>) |
| `ai-gateway/features/models-and-providers.md` | Models and providers | See which models the Langfuse AI Gateway can call, control model access with policies, and choose the right model ID for your client.；AI Gateway, Features, Models and providers, models | [原文](<https://langfuse.com/docs/gateway/features/models>) |
| `ai-gateway/features/rest-api.md` | REST API | Base URLs, authentication, and endpoints of the Langfuse AI Gateway: models, Responses, Chat Completions, Decisions, Embeddings, and Anthropic Messages.；AI Gateway, Features, REST API, rest-api | [原文](<https://langfuse.com/docs/gateway/features/rest-api>) |
| `ai-gateway/features/tracing.md` | Tracing | What the Langfuse AI Gateway records for each model call, the FULL and USAGE ingestion modes, where traces are stored, and headers that enrich them.；AI Gateway, Features, Tracing, tracing | [原文](<https://langfuse.com/docs/gateway/features/tracing>) |
| `ai-gateway/features/virtual-models.md` | Virtual models | Route one AI Gateway model name across multiple connections and providers with weighted load balancing and ordered fallback steps.；AI Gateway, Features, Virtual models, virtual-models | [原文](<https://langfuse.com/docs/gateway/features/virtual-models>) |
| `ai-gateway/get-started/send-your-first-request.md` | Send your first request | Create a personal gateway API key, connect your coding agent, SDK, or app to the Langfuse AI Gateway, and see your first trace.；AI Gateway, Get Started, Send your first request, first-request | [原文](<https://langfuse.com/docs/gateway/get-started/first-request>) |
| `ai-gateway/get-started/set-up-gateway-as-an-admin.md` | Set up Gateway as an admin | Set up the Langfuse AI Gateway for an organization: pick the ingestion project and mode, add provider connections and models, and give your team access.；AI Gateway, Get Started, Set up Gateway as an admin, admin-setup | [原文](<https://langfuse.com/docs/gateway/get-started/admin-setup>) |
| `ai-gateway/overview.md` | Langfuse AI Gateway overview | Send OpenAI and Anthropic API calls through Langfuse to trace every model call, keep provider keys in one place, and track cost, with no SDK or code changes.；AI Gateway, Overview, overview | [原文](<https://langfuse.com/docs/gateway/overview>) |
| `ai-gateway/troubleshooting-and-faq.md` | Troubleshooting and FAQ | Fix common Langfuse AI Gateway errors and review known limitations.；AI Gateway, Troubleshooting and FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/gateway/troubleshooting-and-faq>) |
| `api-and-data-platform/features/agent-skill.md` | Agent Skill | Install the Langfuse agent skill to give your coding agent access to Langfuse tracing, prompt management, datasets, and documentation — right from the editor.；API & Data Platform, Agent Skill, Features, agent-skill | [原文](<https://langfuse.com/docs/api-and-data-platform/features/agent-skill>) |
| `api-and-data-platform/features/cli.md` | CLI | Interact with the full Langfuse API from the command line. Built for AI agents and power users.；API & Data Platform, CLI, Features, cli | [原文](<https://langfuse.com/docs/api-and-data-platform/features/cli>) |
| `api-and-data-platform/features/export-from-ui.md` | Export from UI | Export your Langfuse observability data from the UI for analysis, fine-tuning, and integration with external tools.；API & Data Platform, Export from UI, Features, export-from-ui | [原文](<https://langfuse.com/docs/api-and-data-platform/features/export-from-ui>) |
| `api-and-data-platform/features/export-to-blob-storage.md` | Export to blob storage | Export enriched observations, scores, and legacy traces and observations to Blob Storage, e.g. S3, GCS, or Azure Blob Storage.；API & Data Platform, Export to Blob Storage, Features, export-to-blob-storage | [原文](<https://langfuse.com/docs/api-and-data-platform/features/export-to-blob-storage>) |
| `api-and-data-platform/features/halo.md` | Halo | Use the same Langfuse project tools as external coding agents, directly from the Langfuse UI.；API & Data Platform, Features, Halo, halo | [原文](<https://langfuse.com/docs/api-and-data-platform/features/halo>) |
| `api-and-data-platform/features/mcp-server.md` | Langfuse MCP server | The Langfuse MCP server gives AI agents read and write access to evaluators, scores, datasets, experiments, prompts, traces and metrics in a Langfuse project.；API & Data Platform, Features, MCP Server, mcp-server | [原文](<https://langfuse.com/docs/api-and-data-platform/features/mcp-server>) |
| `api-and-data-platform/features/public-api.md` | Public API | All Langfuse data and features are available via the API. Follow this guide to authenticate, ingest traces, and retrieve observations, scores, and experiments.；API & Data Platform, Features, Public API, public-api | [原文](<https://langfuse.com/docs/api-and-data-platform/features/public-api>) |
| `api-and-data-platform/features/query-via-sdks.md` | Query via SDKs | Query Langfuse data via Python and JS/TS SDKs using the high-performance data APIs.；API & Data Platform, Features, Query via SDKs, query-via-sdk | [原文](<https://langfuse.com/docs/api-and-data-platform/features/query-via-sdk>) |
| `api-and-data-platform/overview.md` | Overview | Langfuse is designed to be extensible and flexible. People using Langfuse are building all kinds of workflows and customizations on top of it. This is powered by our open data platform.；API & Data Platform, Overview, overview | [原文](<https://langfuse.com/docs/api-and-data-platform/overview>) |
| `ask-ai.md` | Ask AI | Ask AI questions about Langfuse features, integrations, SDK usage, and best practices. Get instant answers from our AI assistant trained on documentation, GitHub discussions, and API references.；Ask AI, ask-ai | [原文](<https://langfuse.com/docs/ask-ai>) |
| `evaluation/concepts.md` | Concepts | Learn the fundamental concepts behind LLM evaluation in Langfuse - Scores, Evaluation Methods, Targets, Production Traffic, and Experiments.；Concepts, Evaluation, core-concepts | [原文](<https://langfuse.com/docs/evaluation/core-concepts>) |
| `evaluation/evaluation-methods/annotation-queues.md` | Annotation Queues | Manage your annotation tasks with ease using our new workflow tooling. Create queues, add traces to them, and get a simple UI to review and label LLM application traces in Langfuse.；Annotation Queues, Evaluation, Evaluation Methods, annotation-queues | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/annotation-queues>) |
| `evaluation/evaluation-methods/code-evaluators.md` | Code evaluators | Use Python or TypeScript code in Langfuse to run deterministic evaluations on observations, traces, and experiments.；Code evaluators, Evaluation, Evaluation Methods, code-evaluators | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/code-evaluators>) |
| `evaluation/evaluation-methods/decision-model-evaluators.md` | Decision model evaluators | Use decision models to ask typed questions about observations or traces and write structured evaluation scores.；Decision model evaluators, Evaluation, Evaluation Methods, decision-models | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/decision-models>) |
| `evaluation/evaluation-methods/llm-as-a-judge.md` | LLM-as-a-Judge | Learn how LLM-as-a-Judge evaluation works — use large language models to automatically score, evaluate, and monitor your LLM application outputs at scale with rubric-guided assessments.；Evaluation, Evaluation Methods, LLM-as-a-Judge, llm-as-a-judge | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge>) |
| `evaluation/evaluation-methods/scores-via-api-sdk.md` | Scores via API/SDK | Ingest custom scores via the Langfuse SDKs or API.；Evaluation, Evaluation Methods, Scores via API/SDK, scores-via-sdk | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/scores-via-sdk>) |
| `evaluation/evaluation-methods/scores-via-ui.md` | Scores via UI | Annotate traces and observations with scores in the Langfuse UI to record human-in-the-loop evaluations.；Evaluation, Evaluation Methods, Scores via UI, scores-via-ui | [原文](<https://langfuse.com/docs/evaluation/evaluation-methods/scores-via-ui>) |
| `evaluation/experiments/compare-experiments.md` | Compare experiments | Compare application versions against a baseline, inspect individual regressions, and review failures in Langfuse.；Compare Experiments, Evaluation, Experiments, compare-experiments | [原文](<https://langfuse.com/docs/evaluation/experiments/compare-experiments>) |
| `evaluation/experiments/data-model.md` | Experiments Data Model | Data model for Datasets, DatasetItems, DatasetRuns, DatasetRunItems, and function definitions for Tasks and Evaluators.；Data Model, Evaluation, Experiments, data-model | [原文](<https://langfuse.com/docs/evaluation/experiments/data-model>) |
| `evaluation/experiments/datasets.md` | Datasets | Use Langfuse Datasets to create structured experiments to test and benchmark LLM applications.；Datasets, Evaluation, Experiments, datasets | [原文](<https://langfuse.com/docs/evaluation/experiments/datasets>) |
| `evaluation/experiments/experiments-in-ci-cd.md` | Experiments in CI/CD | Run Langfuse experiments in CI and gate changes before production.；Evaluation, Experiments, Experiments in CI/CD, experiments-ci-cd | [原文](<https://langfuse.com/docs/evaluation/experiments/experiments-ci-cd>) |
| `evaluation/experiments/experiments-via-opentelemetry.md` | Experiments via OpenTelemetry | Group OpenTelemetry traces as Langfuse experiments by attaching experiment and item attributes.；Evaluation, Experiments, Experiments via OpenTelemetry, experiments-via-opentelemetry | [原文](<https://langfuse.com/docs/evaluation/experiments/experiments-via-opentelemetry>) |
| `evaluation/experiments/experiments-via-sdk.md` | Experiments via SDK | Start experiments via the Langfuse SDK to programmatically test your application；Evaluation, Experiments, Experiments via SDK, experiments-via-sdk | [原文](<https://langfuse.com/docs/evaluation/experiments/experiments-via-sdk>) |
| `evaluation/experiments/experiments-via-ui.md` | Experiments via UI | Experiment with different prompt versions and models on a dataset and compare the results side-by-side directly from the Langfuse UI.；Evaluation, Experiments, Experiments via UI, experiments-via-ui | [原文](<https://langfuse.com/docs/evaluation/experiments/experiments-via-ui>) |
| `evaluation/get-started/evaluate-experiments.md` | Evaluate Experiments | Run your first experiment on a Langfuse dataset, evaluate the outputs, and compare prompt changes.；Evaluate Experiments, Evaluation, Get Started, evaluate-experiments | [原文](<https://langfuse.com/docs/evaluation/get-started/evaluate-experiments>) |
| `evaluation/get-started/evaluate-production-traffic.md` | Evaluate Production Traffic | Evaluate production traffic in Langfuse. Set up an evaluator and a rule to run LLM-as-a-Judge or code checks on incoming observations or traces.；Evaluate Production Traffic, Evaluation, Get Started, evaluate-production-traffic | [原文](<https://langfuse.com/docs/evaluation/get-started/evaluate-production-traffic>) |
| `evaluation/more/agent-access.md` | Agentic access | Let AI agents work with scores, datasets, experiments, evaluators, and annotation queues through the Agent Skill, CLI, or MCP server.；Agent Access, Evaluation, More, agentic-access | [原文](<https://langfuse.com/docs/evaluation/more/agentic-access>) |
| `evaluation/more/troubleshooting-and-faq.md` | Troubleshooting and FAQ | Troubleshooting and FAQ for Langfuse Evaluation.；Evaluation, More, Troubleshooting and FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/evaluation/more/troubleshooting-and-faq>) |
| `evaluation/overview.md` | Overview | With Langfuse you can capture all your LLM evaluations in one place. You can combine a variety of different evaluation metrics like model-based evaluations (LLM-as-a-Judge), human annotations or fully custom evaluation workflows via API/SDKs. This allows you to measure quality, tonality, factual accuracy, completeness, and other dimensions of your LLM application.；Evaluation, Overview, overview | [原文](<https://langfuse.com/docs/evaluation/overview>) |
| `evaluation/scores/analytics.md` | Analytics | Analyze and compare evaluation scores to validate reliability, uncover insights, and track quality trends in your LLM application. Visualize score distributions, measure agreement between evaluation methods, and monitor scores over time.；Analytics, Evaluation, Scores, score-analytics | [原文](<https://langfuse.com/docs/evaluation/scores/score-analytics>) |
| `evaluation/scores/data-model.md` | Data Model | Data model for Score and ScoreConfig objects in Langfuse.；Data Model, Evaluation, Scores, data-model | [原文](<https://langfuse.com/docs/evaluation/scores/data-model>) |
| `evaluation/scores/overview.md` | Overview | Scores are Langfuse's universal data object for storing evaluation results. Learn about score types, how to create scores, and when to use them.；Evaluation, Overview, Scores, overview | [原文](<https://langfuse.com/docs/evaluation/scores/overview>) |
| `example-project.md` | Example Project | Try Langfuse in action with a live example project for free. Interact with the chatbot to see new traces and user feedback (👍/👎) in Langfuse. No credit card required.；Example Project, demo | [原文](<https://langfuse.com/docs/demo>) |
| `glossary.md` | Glossary | A comprehensive glossary of key terms and concepts used in Langfuse documentation.；Glossary, glossary | [原文](<https://langfuse.com/docs/glossary>) |
| `index.md` | Overview | Langfuse is an open-source AI engineering platform (GitHub) that helps teams collaboratively debug, analyze, and iterate on their AI agent applications. All platform features are natively integrated to accelerate the development workflow.；Overview, docs | [原文](<https://langfuse.com/docs>) |
| `langfuse-docs-mcp-server.md` | Langfuse docs MCP server | The Langfuse Docs MCP server exposes the Langfuse documentation to AI agents and coding assistants. How to connect it and which tools it provides.；Langfuse docs MCP server, docs-mcp | [原文](<https://langfuse.com/docs/docs-mcp>) |
| `local-development.md` | Local Development | langfuse-lite is a local emulator of Langfuse for development and coding agents. One command, no account, no API keys to create, no Docker. Works with the official Langfuse SDKs and OpenTelemetry for tracing, scores, datasets, and experiments.；Local Development, langfuse-lite | [原文](<https://langfuse.com/docs/langfuse-lite>) |
| `metrics/features/custom-dashboards.md` | Custom dashboards | Calculate cost per trace, error rate, and custom ratios over time with multi-query formulas, and ask Halo or your MCP agent to build and maintain dashboards.；Custom dashboards, Features, Metrics, custom-dashboards | [原文](<https://langfuse.com/docs/metrics/features/custom-dashboards>) |
| `metrics/features/metrics-api.md` | Metrics API | Retrieve custom metrics from Langfuse for flexible analytics and reporting.；Features, Metrics, Metrics API, metrics-api | [原文](<https://langfuse.com/docs/metrics/features/metrics-api>) |
| `metrics/overview.md` | Overview | Improve your LLM application with open source metrics tracking latency, cost, and quality across various dimensions.；Metrics, Overview, overview | [原文](<https://langfuse.com/docs/metrics/overview>) |
| `observability/best-practices.md` | What does a good trace look like? | Best practices for structuring Langfuse traces — scope, nesting, naming, input/output, and attributes — so that debugging, evaluation, and cost tracking work well.；Best Practices, Observability, best-practices | [原文](<https://langfuse.com/docs/observability/best-practices>) |
| `observability/concepts.md` | Concepts | Langfuse (open source) helps you trace and analyze LLM applications. Learn how traces and observations are structured in Langfuse.；Concepts, Observability, data-model | [原文](<https://langfuse.com/docs/observability/data-model>) |
| `observability/features/agent-access.md` | Agentic access | Let AI agents investigate observations, query metrics, and work with your Langfuse observability data through the Agent Skill, CLI, or MCP server.；Agent Access, Features, Observability, agentic-access | [原文](<https://langfuse.com/docs/observability/features/agentic-access>) |
| `observability/features/agent-graphs.md` | Agent Graphs | Visualize and analyze complex agent workflows with Langfuse's agent graph view — as an aggregated overview or an expanded, as-it-ran DAG.；Agent Graphs, Features, Observability, agent-graphs | [原文](<https://langfuse.com/docs/observability/features/agent-graphs>) |
| `observability/features/alerts.md` | Alerts | Set threshold-based alerts on your LLM application metrics and route notifications through automations when thresholds are breached.；Alerts, Features, Observability, alerts | [原文](<https://langfuse.com/docs/observability/features/alerts>) |
| `observability/features/chart-any-table.md` | Chart any table | Toggle the Observations table into a chart over the same query. Pick a chart type, metric, aggregation, and breakdown, then add the chart to a dashboard.；Chart any table, Features, Observability, events-table-charts | [原文](<https://langfuse.com/docs/observability/features/events-table-charts>) |
| `observability/features/comments.md` | Comments | Add contextual comments to traces, observations, sessions, and prompts in Langfuse for team collaboration.；Comments, Features, Observability, comments | [原文](<https://langfuse.com/docs/observability/features/comments>) |
| `observability/features/corrections.md` | Corrections | Capture improved versions of LLM outputs directly in traces and observations to build better datasets and drive continuous improvement.；Corrections, Features, Observability, corrections | [原文](<https://langfuse.com/docs/observability/features/corrections>) |
| `observability/features/environments.md` | Environments | Configure environments to organize your traces, observations, and scores.；Environments, Features, Observability, environments | [原文](<https://langfuse.com/docs/observability/features/environments>) |
| `observability/features/event-queuing-batching.md` | Event queuing/batching | Queuing/batching configuration for Langfuse Tracing.；Event queuing/batching, Features, Observability, queuing-batching | [原文](<https://langfuse.com/docs/observability/features/queuing-batching>) |
| `observability/features/filter-search-bar.md` | Filter search bar | Filter and search traces and observations by typing — fields, operators, wildcards, aliases, and full-text search in one query bar with autocomplete.；Features, Filter Search Bar, Observability, filter-search-bar | [原文](<https://langfuse.com/docs/observability/features/filter-search-bar>) |
| `observability/features/full-text-search.md` | Full-Text Search | Find content across the inputs, outputs, and metadata of your traces and observations with full-text search in Langfuse.；Features, Full-Text Search, Observability, full-text-search | [原文](<https://langfuse.com/docs/observability/features/full-text-search>) |
| `observability/features/log-levels.md` | Log Levels | Use Log Levels to control the verbosity of your logs and highlight errors and warnings.；Features, Log Levels, Observability, log-levels | [原文](<https://langfuse.com/docs/observability/features/log-levels>) |
| `observability/features/masking.md` | Masking | Configure masking to redact sensitive information from Langfuse SDK data and OpenTelemetry span attributes before they are sent to Langfuse.；Features, Masking, Observability, masking | [原文](<https://langfuse.com/docs/observability/features/masking>) |
| `observability/features/mcp-tracing.md` | MCP Tracing | End-to-end tracing of MCP clients and servers with Langfuse.；Features, MCP Tracing, Observability, mcp-tracing | [原文](<https://langfuse.com/docs/observability/features/mcp-tracing>) |
| `observability/features/messages.md` | Messages | Read a trace's LLM calls as trace messages, with repeated history removed. Learn how messages and threads are built, which message formats Langfuse reads, and why a trace can have no messages.；Features, Messages, Observability, messages | [原文](<https://langfuse.com/docs/observability/features/messages>) |
| `observability/features/metadata.md` | Metadata | Add custom metadata to your observations to better understand and correlate your observations；Features, Metadata, Observability, metadata | [原文](<https://langfuse.com/docs/observability/features/metadata>) |
| `observability/features/multi-modality.md` | Multi-Modality | Langfuse fully supports multi-modal LLM traces, including text, images, audio, and attachments.；Features, Multi-Modality, Observability, multi-modality | [原文](<https://langfuse.com/docs/observability/features/multi-modality>) |
| `observability/features/observation-types.md` | Observation Types | Structured tracing with observation types in Langfuse；Features, Observability, Observation Types, observation-types | [原文](<https://langfuse.com/docs/observability/features/observation-types>) |
| `observability/features/pulse.md` | Pulse | A compact outlier chart strip above the Observations table. See count, cost, and latency spikes over time, then click or drag a spike to narrow the table to that window.；Features, Observability, Pulse, pulse | [原文](<https://langfuse.com/docs/observability/features/pulse>) |
| `observability/features/releases-and-versioning.md` | Releases & Versioning | Langfuse allows for rapid iteration on LLM applications by providing insights into the effect of experiments such as A/B tests on LLM costs, latencies and quality.；Features, Observability, Releases & Versioning, releases-and-versioning | [原文](<https://langfuse.com/docs/observability/features/releases-and-versioning>) |
| `observability/features/sampling.md` | Sampling | Configure sampling to control the volume of traces collected by the Langfuse server.；Features, Observability, Sampling, sampling | [原文](<https://langfuse.com/docs/observability/features/sampling>) |
| `observability/features/sessions.md` | Sessions | Track LLM chat conversations across multiple observations and traces into a single session. Replay the entire interaction to debug or analyze the conversation.；Features, Observability, Sessions, sessions | [原文](<https://langfuse.com/docs/observability/features/sessions>) |
| `observability/features/tags.md` | Tags | Tags help to filter and organize traces and observations in Langfuse based on use case, functions/apis used, environment and other criteria.；Features, Observability, Tags, tags | [原文](<https://langfuse.com/docs/observability/features/tags>) |
| `observability/features/token-and-cost-tracking.md` | Token & Cost Tracking | Langfuse tracks usage and cost of LLM generations for various models (incl OpenAI, Anthropic, Google, and more). You can always add your own models.；Features, Observability, Token & Cost Tracking, token-and-cost-tracking | [原文](<https://langfuse.com/docs/observability/features/token-and-cost-tracking>) |
| `observability/features/topics.md` | Topics | Continuously surface topics in your traces to understand which traces matter most.；Features, Observability, Topics, topics | [原文](<https://langfuse.com/docs/observability/features/topics>) |
| `observability/features/trace-ids-and-distributed-tracing.md` | Trace IDs & Distributed Tracing | Use custom trace IDs and tracer IDs for distributed tracing in Langfuse. Link traces across services, use deterministic IDs, and integrate with your existing tracing infrastructure.；Features, Observability, Trace IDs & Distributed Tracing, trace-ids-and-distributed-tracing | [原文](<https://langfuse.com/docs/observability/features/trace-ids-and-distributed-tracing>) |
| `observability/features/trace-urls.md` | Trace URLs | Each trace has a unique URL that you can use to share it with others or to access it directly.；Features, Observability, Trace URLs, url | [原文](<https://langfuse.com/docs/observability/features/url>) |
| `observability/features/user-feedback.md` | User Feedback | Collect user feedback on LLM or agent outputs to improve model performance and user satisfaction.；Features, Observability, User Feedback, user-feedback | [原文](<https://langfuse.com/docs/observability/features/user-feedback>) |
| `observability/features/user-tracking.md` | User Tracking | User-level LLM observability to track token usage, usage volume and individual user feedback.；Features, Observability, User Tracking, users | [原文](<https://langfuse.com/docs/observability/features/users>) |
| `observability/features/web-callouts.md` | Web Callouts | Trigger an HTTP callout from a trace, observation, or session in Langfuse.；Features, Observability, Web Callouts, web-callouts | [原文](<https://langfuse.com/docs/observability/features/web-callouts>) |
| `observability/get-started.md` | Get Started | Get started with LLM observability with Langfuse in minutes before diving into all platform features.；Get Started, Observability, get-started | [原文](<https://langfuse.com/docs/observability/get-started>) |
| `observability/overview.md` | Overview | Open source application tracing and observability for LLM apps. Capture traces, monitor latency, track costs, and debug issues across OpenAI, LangChain, LlamaIndex, and more.；Observability, Overview, overview | [原文](<https://langfuse.com/docs/observability/overview>) |
| `observability/sdks/advanced-features.md` | Advanced Features | Configure masking, logging, sampling, multi-project routing, evaluations, and environment-specific behaviors for Python and JS/TS.；Advanced Features, Observability, SDKs, advanced-features | [原文](<https://langfuse.com/docs/observability/sdk/advanced-features>) |
| `observability/sdks/instrumentation.md` | Instrumentation | Use native integrations or custom instrumentation patterns in Python and JavaScript/TypeScript to capture rich traces.；Instrumentation, Observability, SDKs, instrumentation | [原文](<https://langfuse.com/docs/observability/sdk/instrumentation>) |
| `observability/sdks/overview.md` | Overview | Fully typed SDKs for Python and JavaScript/TypeScript with unified setup, instrumentation, and advanced guidance.；Observability, Overview, SDKs, overview | [原文](<https://langfuse.com/docs/observability/sdk/overview>) |
| `observability/sdks/troubleshooting-and-faq.md` | Troubleshooting & FAQ | Resolve common Python and JS/TS SDK issues with side-by-side guidance.；Observability, SDKs, Troubleshooting & FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/observability/sdk/troubleshooting-and-faq>) |
| `observability/sdks/upgrade-path/index.md` | Upgrade path | Migration guides for Python SDK v4 → v5, v3 → v4, v2 → v3 and JS/TS SDK v5 → v6, v4 → v5, v3 → v4.；Observability, SDKs, Upgrade Path, Upgrade path, upgrade-path | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path>) |
| `observability/sdks/upgrade-path/js-ts-v3-to-v4.md` | JS/TS v3 → v4 | Migration guide for upgrading the Langfuse JS/TS SDK from v3 to v4.；JS/TS v3 → v4, Observability, SDKs, Upgrade Path, js-v3-to-v4 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/js-v3-to-v4>) |
| `observability/sdks/upgrade-path/js-ts-v4-to-v5.md` | JS/TS v4 → v5 | Migration guide for upgrading the Langfuse JS/TS SDK from v4 to v5.；JS/TS v4 → v5, Observability, SDKs, Upgrade Path, js-v4-to-v5 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/js-v4-to-v5>) |
| `observability/sdks/upgrade-path/js-ts-v5-to-v6.md` | JS/TS v5 → v6 | Migration guide for upgrading the Langfuse JS/TS SDK from v5 to v6.；JS/TS v5 → v6, Observability, SDKs, Upgrade Path, js-v5-to-v6 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/js-v5-to-v6>) |
| `observability/sdks/upgrade-path/python-v2-to-v3.md` | Python v2 → v3 | Migration guide for upgrading the Langfuse Python SDK from v2 to v3.；Observability, Python v2 → v3, SDKs, Upgrade Path, python-v2-to-v3 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/python-v2-to-v3>) |
| `observability/sdks/upgrade-path/python-v3-to-v4.md` | Python v3 → v4 | Migration guide for upgrading the Langfuse Python SDK from v3 to v4.；Observability, Python v3 → v4, SDKs, Upgrade Path, python-v3-to-v4 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/python-v3-to-v4>) |
| `observability/sdks/upgrade-path/python-v4-to-v5.md` | Python v4 → v5 | Migration guide for upgrading the Langfuse Python SDK from v4 to v5.；Observability, Python v4 → v5, SDKs, Upgrade Path, python-v4-to-v5 | [原文](<https://langfuse.com/docs/observability/sdk/upgrade-path/python-v4-to-v5>) |
| `observability/troubleshooting-and-faq.md` | Troubleshooting & FAQ | Troubleshooting and FAQ for Langfuse Tracing.；Observability, Troubleshooting & FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/observability/troubleshooting-and-faq>) |
| `prompt-and-skill-management/concepts.md` | Concepts | Core concepts of Langfuse Prompt and Skill Management, including runtime behavior, versioning, labels, structure, and configuration.；Concepts, Prompt & Skill Management, concepts | [原文](<https://langfuse.com/docs/prompt-and-skill-management/concepts>) |
| `prompt-and-skill-management/features/a-b-testing.md` | A/B Testing | Use Open Source Prompt Management in Langfuse to systematically test and improve your LLM prompts with A/B testing.；A/B Testing, Features, Prompt & Skill Management, a-b-testing | [原文](<https://langfuse.com/docs/prompt-management/features/a-b-testing>) |
| `prompt-and-skill-management/features/caching.md` | Caching | Langfuse prompts are cached client-side in the SDKs, so there's no latency impact after the first use.；Caching, Features, Prompt & Skill Management, caching | [原文](<https://langfuse.com/docs/prompt-management/features/caching>) |
| `prompt-and-skill-management/features/composability.md` | Prompt Composability | Reference other prompts in your prompts using a simple tag format.；Composability, Features, Prompt & Skill Management, composability | [原文](<https://langfuse.com/docs/prompt-management/features/composability>) |
| `prompt-and-skill-management/features/config.md` | Config | The prompt config in Langfuse is an optional JSON object attached to each prompt that stores structured data such as model parameters (like model name, temperature), function/tool parameters, or JSON schemas.；Config, Features, Prompt & Skill Management, config | [原文](<https://langfuse.com/docs/prompt-management/features/config>) |
| `prompt-and-skill-management/features/folders.md` | Folders | Organize prompts into virtual folders to group prompts with similar purposes. Use folder hierarchies to manage prompt libraries at scale.；Features, Folders, Prompt & Skill Management, folders | [原文](<https://langfuse.com/docs/prompt-management/features/folders>) |
| `prompt-and-skill-management/features/github-integration.md` | GitHub Integration | Integrate Langfuse prompts with GitHub using webhooks for version control, CI/CD workflows, and automated synchronization；Features, GitHub Integration, Prompt & Skill Management, github-integration | [原文](<https://langfuse.com/docs/prompt-management/features/github-integration>) |
| `prompt-and-skill-management/features/guaranteed-availability.md` | Guaranteed Availability | Ensure 100% availability of prompts by pre-fetching them on application startup and providing a fallback prompt.；Features, Guaranteed Availability, Prompt & Skill Management, guaranteed-availability | [原文](<https://langfuse.com/docs/prompt-management/features/guaranteed-availability>) |
| `prompt-and-skill-management/features/message-placeholders.md` | Message Placeholders | Use message placeholders in chat prompts to insert a list of chat messages at specific positions within a chat prompt.；Features, Message Placeholders, Prompt & Skill Management, message-placeholders | [原文](<https://langfuse.com/docs/prompt-management/features/message-placeholders>) |
| `prompt-and-skill-management/features/n8n-node.md` | n8n Node | Community-maintained n8n node that enables seamless integration of Langfuse prompt management capabilities into n8n workflows.；Features, Prompt & Skill Management, n8n Node, n8n-node | [原文](<https://langfuse.com/docs/prompt-management/features/n8n-node>) |
| `prompt-and-skill-management/features/playground.md` | Playground | Test, iterate, and compare different prompts and models within the LLM Playground.；Features, Playground, Prompt & Skill Management, playground | [原文](<https://langfuse.com/docs/prompt-management/features/playground>) |
| `prompt-and-skill-management/features/prompt-link-to-traces.md` | Link to Traces | Link Langfuse Prompts to Traces.；Features, Link to Traces, Prompt & Skill Management, link-to-traces | [原文](<https://langfuse.com/docs/prompt-management/features/link-to-traces>) |
| `prompt-and-skill-management/features/prompt-version-control.md` | Version Control | Use prompt labels to fetch specific prompt versions in the SDKs.；Features, Prompt & Skill Management, Version Control, prompt-version-control | [原文](<https://langfuse.com/docs/prompt-management/features/prompt-version-control>) |
| `prompt-and-skill-management/features/skill-link-to-traces.md` | Link to Traces | Report available skills on generations and inspect skill-loading tools in Langfuse traces.；Features, Link to Traces, Prompt & Skill Management, tracing | [原文](<https://langfuse.com/docs/skill-management/tracing>) |
| `prompt-and-skill-management/features/skill-version-control.md` | Version Control | Use skill labels to fetch specific skill versions with the CLI, SDKs, or API.；Features, Prompt & Skill Management, Version Control, version-control | [原文](<https://langfuse.com/docs/skill-management/version-control>) |
| `prompt-and-skill-management/features/variables.md` | Variables | Insert dynamic text into prompts using variables that are resolved at runtime.；Features, Prompt & Skill Management, Variables, variables | [原文](<https://langfuse.com/docs/prompt-management/features/variables>) |
| `prompt-and-skill-management/features/webhooks.md` | Webhooks | Use webhooks to receive real‑time notifications whenever a prompt version is created, updated, or deleted in Langfuse.；Features, Prompt & Skill Management, Webhooks, webhooks-slack-integrations | [原文](<https://langfuse.com/docs/prompt-management/features/webhooks-slack-integrations>) |
| `prompt-and-skill-management/get-started/get-started-with-prompts.md` | Get Started | Get started with Langfuse Prompt Management.；Get Started, Get Started with Prompts, Prompt & Skill Management, get-started | [原文](<https://langfuse.com/docs/prompt-management/get-started>) |
| `prompt-and-skill-management/get-started/get-started-with-skills.md` | Get Started | Create a versioned agent skill and load it with the CLI, Python SDK, JavaScript/TypeScript SDK, or REST API.；Get Started, Get Started with Skills, Prompt & Skill Management, get-started | [原文](<https://langfuse.com/docs/skill-management/get-started>) |
| `prompt-and-skill-management/more/agent-access.md` | Agentic Prompt Management | Let AI agents retrieve, create, migrate, and update Langfuse prompts through the Agent Skill, CLI, or MCP server.；Agent Access, More, Prompt & Skill Management, agentic-access | [原文](<https://langfuse.com/docs/prompt-management/features/agentic-access>) |
| `prompt-and-skill-management/more/troubleshooting-and-faq.md` | Troubleshooting and FAQ | Troubleshooting and FAQ for Langfuse Prompt and Skill Management.；More, Prompt & Skill Management, Troubleshooting and FAQ, troubleshooting-and-faq | [原文](<https://langfuse.com/docs/prompt-management/troubleshooting-and-faq>) |
| `prompt-and-skill-management/overview.md` | Overview | Manage and version your prompts and agent skills in Langfuse (open source). Update them without redeploying your application.；Overview, Prompt & Skill Management, overview | [原文](<https://langfuse.com/docs/prompt-and-skill-management/overview>) |
| `prompt-and-skill-management/prompts/overview.md` | Overview | Manage and version your prompts in Langfuse (open source). When retrieved, they are cached by the Langfuse SDKs for low latency.；Overview, Prompt & Skill Management, Prompts, overview | [原文](<https://langfuse.com/docs/prompt-management/overview>) |
| `prompt-and-skill-management/skills/overview.md` | Overview | Manage agent instructions and supporting files as versioned skills in Langfuse.；Overview, Prompt & Skill Management, Skills, overview | [原文](<https://langfuse.com/docs/skill-management/overview>) |
| `roadmap.md` | Roadmap | Explore the current product focus areas for Langfuse.；Roadmap, roadmap | [原文](<https://langfuse.com/docs/roadmap>) |
| `security-and-guardrails.md` | Security & Guardrails | Comprehensive guide to LLM security guardrails — protect against prompt injection, PII leakage, and harmful content. Learn how to use LLM Guard, NeMo Guardrails, and Langfuse to monitor and evaluate LLM safety.；Security & Guardrails, security-and-guardrails | [原文](<https://langfuse.com/docs/security-and-guardrails>) |
| `versions-and-compatibility.md` | Versions & Compatibility | How Langfuse server, SDK, and API versions relate across Langfuse Cloud and self-hosted deployments, including the SDK ↔ server compatibility matrix.；Versions & Compatibility, compatibility | [原文](<https://langfuse.com/docs/compatibility>) |
