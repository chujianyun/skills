# Glossary

This glossary provides definitions for key terms and concepts used throughout the Langfuse documentation. Use the filters below to browse by category or search for specific terms.

## A

<a id="agent"></a>
### Agent

Also known as: Observation Type

An observation type that represents an AI agent workflow, including multi-step reasoning processes, tool orchestration, and autonomous decision-making. Used to track agent behavior and interactions.

Categories: Observability

Related: Observation, Tool, Agent Graph, Span

[Learn more](observability/features/observation-types.md)

<a id="agent-graph"></a>
### Agent Graph

A visual representation of complex AI agent workflows in Langfuse. Agent graphs help you understand and debug multi-step reasoning processes and agent interactions by displaying the flow of observations within a trace.

Categories: Observability

Related: Trace, Observation, Agent, Span

[Learn more](observability/features/agent-graphs.md)

<a id="agentic-access"></a>
### Agentic Access

Ways for AI agents to work with Langfuse data and workflows programmatically, via the Langfuse Agent Skill, CLI, or MCP server, across observability, evaluation, and prompt management.

Categories: Platform

Related: MCP Server, Public API, SDK, Langfuse CLI

[Learn more](observability/features/agent-access.md)

<a id="ai-engineering-loop"></a>
### AI Engineering Loop

A lifecycle for continuously improving AI-powered systems by connecting production visibility with development workflows. It moves from tracing and monitoring real behavior to building datasets, running experiments, and evaluating changes before the cycle starts again.

Categories: Observability, Evaluation

Related: Trace, LLM-as-a-Judge, Dataset, Evaluator

[Learn more](https://langfuse.com/academy/ai-engineering-loop)

<a id="ai-gateway"></a>
### AI Gateway

Also known as: Langfuse AI Gateway

A Langfuse service between your applications and model providers. Clients send OpenAI- or Anthropic-format requests with a gateway key; the gateway routes each request to a provider connection. When tracing is enabled, it records model calls as Langfuse generations, which can join an existing trace.

Categories: Platform, Observability

Related: Gateway Key, Provider Connection, Budget, Gateway Guardrail

[Learn more](ai-gateway/overview.md)

<a id="alert"></a>
### Alert

A threshold-based notification on a metric such as cost, latency, or an evaluator score. When the threshold is breached, Langfuse notifies a Slack channel, triggers a GitHub Action, or calls a webhook through an automation.

Categories: Observability, Platform

Related: Evaluator, Score, Evaluating Production Traffic

[Learn more](observability/features/alerts.md)

<a id="annotation-queue"></a>
### Annotation Queue

A manual evaluation method that allows domain experts to review and add scores and comments to traces, observations, or sessions. Useful for building ground truth, systematic labeling, and team collaboration.

Categories: Evaluation

Related: Score, Trace, Session, Evaluating Production Traffic

[Learn more](evaluation/evaluation-methods/annotation-queues.md)

<a id="api-key"></a>
### API Key

Credentials used to authenticate with the Langfuse API and SDKs. API keys consist of a public key and secret key. Project API keys are managed in project settings and can be limited to permissions such as Developer, Viewer, Application, or Scores ingestion. Both project and organization API keys can have an expiration date.

Categories: Platform, API

Related: Project, Organization API Key, Public API, SDK

[Learn more](administration/access-control-rbac.md#api-keys)

## B

<a id="backfill"></a>
### Backfill

Running an evaluator on recent historical observations when you attach it to a rule, so evaluating production traffic starts with scores for data that arrived before the rule was enabled.

Categories: Evaluation

Related: Evaluating Production Traffic, Rule, Evaluator, Batch Evaluation

[Learn more](evaluation/concepts.md#backfill-evaluator-scores)

<a id="baseline"></a>
### Baseline

Also known as: Baseline run

The reviewed experiment run that candidate runs are compared against. The experiment comparison view shows score changes relative to the baseline and lets you filter items to find regressions.

Categories: Evaluation

Related: Dataset Experiment, Dataset, Score

[Learn more](evaluation/experiments/compare-experiments.md)

<a id="batch-evaluation"></a>
### Batch Evaluation

Scoring a selected set of historical observations after they have been ingested. Useful for testing a new or updated evaluator against existing production data.

Categories: Evaluation

Related: Evaluating Production Traffic, Backfill, Evaluator, Observation

[Learn more](evaluation/concepts.md#batch-evaluation)

<a id="billable-unit"></a>
### Billable Unit

A measure of Langfuse Cloud usage. Each trace, observation, score, and facet result counts as one unit.

Categories: Platform

Related: Trace, Observation, Score

[Learn more](administration/billable-units.md)

<a id="blob-storage-export"></a>
### Blob Storage Export

Also known as: Blob storage integration

A scheduled export of observations and scores to Amazon S3, Google Cloud Storage, or Azure Blob Storage. Field groups control which columns each export file includes, for example score metadata or score provenance.

Categories: API, Platform

Related: Observation, Score, Public API

[Learn more](api-and-data-platform/features/export-to-blob-storage.md)

<a id="budget"></a>
### Budget

A USD spend limit on AI Gateway traffic for a gateway key, a user, an organization group, or the whole organization. Once a budget is reached, the gateway rejects new requests until the budget resets.

Categories: Platform

Related: AI Gateway, Gateway Key

[Learn more](ai-gateway/features/budgets.md)

## C

<a id="chain"></a>
### Chain

Also known as: Observation Type

An observation type that represents a link between different application steps, such as passing context from a retriever to an LLM call.

Categories: Observability

Related: Observation, Span, Retriever, Generation

[Learn more](observability/features/observation-types.md)

<a id="chat-prompt"></a>
### Chat Prompt

Also known as: Message Prompt

A prompt type that consists of an array of messages with specific roles (system, user, assistant). Useful for managing complete conversation structures and chat history.

Categories: Prompts

Related: Text Prompt, Prompt Management, Prompt Variables

[Learn more](prompt-and-skill-management/concepts.md#text-vs-chat-prompts)

<a id="code-evaluator"></a>
### Code Evaluator

An evaluator that runs Python or TypeScript code in Langfuse to score observations and experiments deterministically, without calling an LLM.

Categories: Evaluation

Related: Evaluator, LLM-as-a-Judge, Score, Rule

[Learn more](evaluation/evaluation-methods/code-evaluators.md)

<a id="custom-dashboards"></a>
### Custom Dashboards

Flexible, self-service analytics dashboards that allow you to visualize and monitor metrics from your LLM application. Dashboards support multiple chart types, filtering, and multi-level aggregations.

Categories: Observability

Related: Score, Token, Pulse

[Learn more](metrics/features/custom-dashboards.md)

## D

<a id="dataset"></a>
### Dataset

A collection of test cases (dataset items) used to test and benchmark LLM applications. Datasets contain inputs and optionally expected outputs for systematic testing.

Categories: Evaluation

Related: Dataset Item, Dataset Experiment, Evaluating Experiments

[Learn more](evaluation/experiments/datasets.md)

<a id="dataset-experiment"></a>
### Dataset Experiment

Also known as: Dataset Run, Experiment Run

Also known as a Dataset Run. The execution of a dataset through your LLM application, producing outputs that can be evaluated. Links dataset items to their corresponding traces.

Categories: Evaluation

Related: Dataset, Dataset Item, Task, Score

[Learn more](evaluation/experiments/data-model.md#datasetrun-experiment-run)

<a id="dataset-item"></a>
### Dataset Item

An individual test case within a dataset. Each item contains an input (the scenario to test) and optionally an expected output.

Categories: Evaluation

Related: Dataset, Dataset Experiment, Task

[Learn more](evaluation/experiments/data-model.md#datasetitem-object)

<a id="decision-model-evaluator"></a>
### Decision Model Evaluator

Also known as: Jev as a Judge, Decision model

An evaluator that uses a decision model, such as TypeSafe Jev, an OpenAI decision model, or another System One-compatible model, to answer typed questions about each observation instead of generating free-form text. Each Choice, Score, or Yes / no question writes one score.

Categories: Evaluation

Related: Evaluator, LLM-as-a-Judge, Code Evaluator, LLM Connection

[Learn more](evaluation/evaluation-methods/decision-model-evaluators.md)

## E

<a id="embedding"></a>
### Embedding

Also known as: Observation Type

An observation type that represents a call to an LLM to generate embeddings. Can include model information, token usage, and costs.

Categories: Observability

Related: Observation, Generation, Retriever, Token

[Learn more](observability/features/observation-types.md)

<a id="environment"></a>
### Environment

A way to organize traces, observations, and scores from different deployment contexts (e.g., production, staging, development). Helps keep data separate while using the same project.

Categories: Observability

Related: Project, Trace, Tags

[Learn more](observability/features/environments.md)

<a id="evaluating-experiments"></a>
### Evaluating Experiments

Also known as: Offline Evaluation

Testing your application against a fixed dataset before deployment (also called offline evaluation). Used to validate changes and catch regressions during development.

Categories: Evaluation

Related: Dataset, Evaluating Production Traffic, Score, Dataset Experiment, Offline Evaluation

[Learn more](evaluation/get-started/evaluate-experiments.md)

<a id="evaluating-production-traffic"></a>
### Evaluating Production Traffic

Also known as: Online Evaluation

Scoring production traces continuously to catch issues in real traffic (also called online evaluation). Helps identify edge cases and monitor application quality in production.

Categories: Evaluation

Related: Trace, Score, Evaluating Experiments, LLM-as-a-Judge, Online Evaluation

[Learn more](evaluation/get-started/evaluate-production-traffic.md)

<a id="evaluation-method"></a>
### Evaluation Method

A function that scores traces, observations, sessions, or dataset runs. Methods include LLM-as-a-Judge for subjective assessments, Annotation Queues for human review, Scores via UI for spot checks, and Scores via API/SDK for programmatic evaluation.

Categories: Evaluation

Related: Score, LLM-as-a-Judge, Annotation Queue, Dataset Experiment

[Learn more](evaluation/concepts.md#evaluation-methods)

<a id="evaluator"></a>
### Evaluator

Also known as: Scorer, Grader, Judge

An observation type that represents functions assessing the relevance, correctness, or helpfulness of LLM outputs. Also refers to the function that scores experiment results.

Categories: Observability

Related: Score, LLM-as-a-Judge, Observation, Evaluation Method

[Learn more](observability/features/observation-types.md)

<a id="event"></a>
### Event

Also known as: Observation Type

A basic observation type used to track discrete events in a trace. Events are the building blocks of tracing.

Categories: Observability

Related: Observation, Span, Trace

[Learn more](observability/features/observation-types.md)

## F

<a id="facet"></a>
### Facet

A question Topics answers about each trace, such as Intent, Sentiment, Outcome, or Issues. Each facet produces its own set of topics.

Categories: Observability

Related: Topics, Trace

[Learn more](observability/features/topics.md#how-it-works)

<a id="filter-search-bar"></a>
### Filter Search Bar

A single-line query bar for filtering and searching the Observations and Traces tables by typing field:value expressions instead of assembling filters in the sidebar. Supports operators, wildcards, negation, and an Ask AI button that drafts filters from a plain-language description.

Categories: Observability

Related: Trace, Observation, Tags, Environment

[Learn more](observability/features/filter-search-bar.md)

<a id="fips-mode"></a>
### FIPS Mode

A setting for Self-Hosted Government deployments (`LANGFUSE_REQUIRE_FIPS=true`) that runs Langfuse's cryptography on FIPS 140-3 validated modules and refuses to start if the environment does not meet the requirements.

Categories: Platform

Related: Organization

[Learn more](https://langfuse.com/self-hosting/configuration/fips-mode)

<a id="flush"></a>
### Flush

The process of sending buffered trace data to the Langfuse server. Important for short-lived applications to ensure no data is lost when the process terminates.

Categories: SDK

Related: SDK, Trace, Instrumentation

[Learn more](observability/sdks/instrumentation.md#client-lifecycle--flushing)

## G

<a id="gateway-guardrail"></a>
### Gateway Guardrail

An AI Gateway rule that inspects model requests and responses with pattern rules, external providers, or decision models, and blocks, redacts, or logs matches such as PII, secrets, or prompt injection.

Categories: Platform

Related: AI Gateway, Guardrail, Decision Model Evaluator

[Learn more](ai-gateway/features/guardrails.md)

<a id="gateway-key"></a>
### Gateway Key

Also known as: User key, Service account key

An API key that authenticates a client to the AI Gateway. A user key belongs to one person and stops working when they lose gateway access; a service account key belongs to the organization and is meant for CI and shared services.

Categories: Platform

Related: AI Gateway, Provider Connection, Budget, API Key

[Learn more](ai-gateway/features/authentication.md#key-types)

<a id="generation"></a>
### Generation

Also known as: Observation Type

An observation type that logs outputs from AI models including prompts, completions, token usage, and costs. The most common observation type for LLM calls.

Categories: Observability

Related: Observation, Token, Span

[Learn more](observability/features/observation-types.md)

<a id="guardrail"></a>
### Guardrail

Also known as: Observation Type

An observation type that represents a component protecting against malicious content, jailbreaks, or other security risks.

Categories: Observability

Related: Observation, Trace, Agent, Gateway Guardrail

[Learn more](observability/features/observation-types.md)

## H

<a id="langfuse-assistant"></a>
### Halo

The Langfuse assistant for exploring project data and Langfuse workflows in plain language. It queries traces, observations, sessions, and metrics through the Langfuse MCP server, searches documentation, and proposes navigation actions that you confirm.

Categories: Platform

Related: MCP Server, Trace, Observation, Session

[Learn more](api-and-data-platform/features/halo.md)

## I

<a id="instance-switcher"></a>
### Instance Switcher

A self-hosted Enterprise Edition feature that lists your Langfuse deployments (e.g. development, staging, production) in the sidebar user menu so you can switch between them without keeping URLs elsewhere. Mirrors the region switcher on Langfuse Cloud.

Categories: Platform

Related: Organization, Project

[Learn more](https://langfuse.com/self-hosting/administration/ui-customization#instance-switcher)

<a id="instrumentation"></a>
### Instrumentation

The process of adding code to record application behavior. Langfuse provides context managers, observe wrappers, and manual observation methods for instrumenting your application.

Categories: SDK, Observability

Related: SDK, Trace, Observation, Flush

[Learn more](observability/sdks/instrumentation.md)

## L

<a id="langfuse-agent-skill"></a>
### Langfuse Agent Skill

The skill published by Langfuse that teaches AI coding agents how to use Langfuse for tracing, evaluation, and prompt management. Not to be confused with skills you store and version in Langfuse.

Categories: Platform

Related: Agentic Access, Skill, Langfuse CLI, MCP Server

[Learn more](api-and-data-platform/features/agent-skill.md)

<a id="langfuse-cli"></a>
### Langfuse CLI

A command-line tool that wraps the Langfuse Public API, letting you manage prompts, evaluators, datasets, and other resources from the terminal or from AI coding agents. Supports pinning or auto-detecting a server's API version, so it works against self-hosted deployments running older releases.

Categories: API, Platform

Related: Public API, MCP Server, Agentic Access, SDK

[Learn more](api-and-data-platform/features/cli.md)

<a id="langfuse-lite"></a>
### langfuse-lite

A local emulator of Langfuse for development and coding agent sandboxes. It runs as one process with one SQLite file, without an account or Docker, and works with the official Langfuse SDKs and OpenTelemetry.

Categories: Platform, SDK

Related: SDK, OpenTelemetry, Tracing

[Learn more](local-development.md)

<a id="llm-connection"></a>
### LLM Connection

An API key configuration that allows Langfuse to call LLM models in the Playground, in experiments, and for LLM-as-a-Judge and decision model evaluators. Connections can be configured per project or once per organization and shared with all its projects; a project connection with the same name takes precedence.

Categories: Platform

Related: Playground, LLM-as-a-Judge, Decision Model Evaluator

[Learn more](administration/llm-connections.md)

<a id="llm-as-a-judge"></a>
### LLM-as-a-Judge

An evaluation method that uses an LLM to score the output of your application based on custom criteria. Provides scalable, repeatable evaluations with chain-of-thought reasoning.

Categories: Evaluation

Related: Score, Evaluator, Evaluating Production Traffic, Evaluating Experiments

[Learn more](evaluation/evaluation-methods/llm-as-a-judge.md)

<a id="log-view"></a>
### Log View

Shows all observations concatenated. Great for quickly scanning through them.

Categories: Observability

Related: Agent Graph

[Learn more](observability/overview.md)

## M

<a id="mcp-server"></a>
### MCP Server

A Model Context Protocol server that enables AI-powered tools to interact with Langfuse data. Used for advanced integrations and AI-assisted workflows.

Categories: Platform

Related: Public API, SDK, Langfuse CLI

[Learn more](api-and-data-platform/features/mcp-server.md)

<a id="metrics-api"></a>
### Metrics API

An API endpoint for retrieving customized analytics from Langfuse data. Allows specifying dimensions, metrics, filters, and time granularity to build custom reports and dashboards for LLM applications.

Categories: API

Related: Custom Dashboards, Public API, Token

[Learn more](metrics/features/metrics-api.md)

<a id="model-definition"></a>
### Model Definition

A configuration that stores pricing information for an LLM model. Model definitions specify the cost per input and output token, enabling Langfuse to automatically calculate the price of generations based on token usage.

Categories: Observability

Related: Token, Generation, Custom Dashboards

[Learn more](observability/features/token-and-cost-tracking.md)

## O

<a id="observation"></a>
### Observation

An individual step within a trace. Observations can be of different types (span, generation, event, tool, etc.) and can be nested to represent hierarchical workflows. Langfuse calls OpenTelemetry spans observations.

Categories: Observability

Related: Trace, Span, Generation, Event

[Learn more](observability/concepts.md)

<a id="offline-evaluation"></a>
### Offline Evaluation

Common industry term for testing an application against a fixed dataset before deployment. In Langfuse, this is called Evaluating Experiments.

Categories: Evaluation

Related: Evaluating Experiments, Dataset, Dataset Experiment, Score

[Learn more](evaluation/get-started/evaluate-experiments.md)

<a id="online-evaluation"></a>
### Online Evaluation

Common industry term for scoring traces in production to catch issues in real traffic. In Langfuse, this is called Evaluating Production Traffic.

Categories: Evaluation

Related: Evaluating Production Traffic, Trace, Rule, LLM-as-a-Judge

[Learn more](evaluation/get-started/evaluate-production-traffic.md)

<a id="opentelemetry"></a>
### OpenTelemetry

Also known as: OTel

An open standard for collecting telemetry data from applications. Langfuse is built on OpenTelemetry, enabling interoperability and reducing vendor lock-in.

Categories: Observability, SDK

Related: Trace, Span, Instrumentation

[Learn more](https://langfuse.com/integrations/native/opentelemetry)

<a id="organization"></a>
### Organization

A top-level entity in Langfuse that contains projects. Organizations manage billing, team members, and SSO configuration.

Categories: Platform

Related: Project, RBAC

[Learn more](administration/access-control-rbac.md)

<a id="organization-api-key"></a>
### Organization API Key

Also known as: Organization-scoped API key

An API key scoped to a whole organization instead of a single project. Used with the Organization Management API and SCIM to administer projects, members, and organization-level LLM connections.

Categories: Platform, API

Related: API Key, Organization, RBAC, LLM Connection

[Learn more](administration/scim-and-org-api.md)

## P

<a id="playground"></a>
### Playground

The LLM Playground where you can test, iterate, and compare different prompts and models directly in Langfuse without writing code.

Categories: Prompts

Related: Chat Prompt, Text Prompt, LLM Connection

[Learn more](prompt-and-skill-management/features/playground.md)

<a id="project"></a>
### Project

A container that groups all Langfuse data within an organization. Projects enable fine-grained role-based access control and separate data for different applications.

Categories: Platform

Related: Organization, RBAC, API Key, Environment

[Learn more](administration/access-control-rbac.md)

<a id="prompt-label"></a>
### Prompt Label

A label that can be assigned to a prompt version. Used to mark prompt versions as production or staging to fetch them via the SDK or API.

Categories: Prompts

Related: Prompt Management, Protected Prompt Label

[Learn more](prompt-and-skill-management/features/prompt-version-control.md)

<a id="prompt-management"></a>
### Prompt Management

A systematic approach to storing, versioning, and retrieving prompts for LLM applications. Decouples prompt updates from code deployment.

Categories: Prompts

Related: Chat Prompt, Text Prompt, Prompt Variables, Playground

[Learn more](prompt-and-skill-management/prompts/overview.md)

<a id="prompt-variables"></a>
### Prompt Variables

Placeholders in prompts that are dynamically filled at runtime. Allow creating reusable prompt templates with customizable content.

Categories: Prompts

Related: Prompt Management, Chat Prompt, Text Prompt

[Learn more](prompt-and-skill-management/features/variables.md)

<a id="protected-prompt-label"></a>
### Protected Prompt Label

Restricts the ability to modify certain prompt labels (e.g. production) from being added to new prompt versions to admins and owners. This prevents accidental or unauthorized changes to production prompts.

Categories: Prompts

Related: Prompt Management, Environment

[Learn more](prompt-and-skill-management/features/prompt-version-control.md)

<a id="provider-connection"></a>
### Provider Connection

A model provider credential (an API key, IAM role, Microsoft Entra ID identity, or Google Cloud service account key) stored once for the organization and used only by the AI Gateway. The connection name is the prefix of a gateway model ID, for example openai-prod:<model>.

Categories: Platform

Related: AI Gateway, Gateway Key, LLM Connection

[Learn more](ai-gateway/concepts.md#routing)

<a id="public-api"></a>
### Public API

The REST API that provides access to all Langfuse data and features. Used for custom integrations, workflows, and programmatic access.

Categories: API

Related: SDK, API Key, MCP Server, Langfuse CLI

[Learn more](api-and-data-platform/features/public-api.md)

<a id="pulse"></a>
### Pulse

A compact outlier-chart strip above the Observations table that surfaces count, cost, and latency spikes over time. Clicking or dragging a spike narrows the table to that time window.

Categories: Observability

Related: Observation, Custom Dashboards

[Learn more](observability/features/pulse.md)

## R

<a id="rbac"></a>
### RBAC

Also known as: Role-Based Access Control

Role-Based Access Control that manages permissions within Langfuse. Roles include Owner, Admin, Member, Viewer, and None, each with specific scopes.

Categories: Platform

Related: Organization, Project

[Learn more](administration/access-control-rbac.md)

<a id="remote-experiment"></a>
### Remote Experiment

A webhook-based trigger that allows running SDK experiments from the Langfuse UI. Configure a webhook URL and default config, then trigger experiments that fetch the dataset, run your application, and ingest scores back into Langfuse.

Categories: Evaluation

Related: Dataset, Dataset Experiment, Score

[Learn more](evaluation/experiments/experiments-via-sdk.md#optional-trigger-sdk-experiment-from-ui)

<a id="retriever"></a>
### Retriever

Also known as: Observation Type

An observation type that represents data retrieval steps, such as calls to vector stores or databases in RAG applications.

Categories: Observability

Related: Observation, Chain, Embedding

[Learn more](observability/features/observation-types.md)

<a id="rule"></a>
### Rule

A configuration that selects incoming observations using filters and a sampling rate, then triggers one or more evaluators to score them.

Categories: Evaluation

Related: Evaluator, Observation, Evaluating Production Traffic, Score

[Learn more](evaluation/concepts.md#evaluators-and-rules)

## S

<a id="score"></a>
### Score

The output of an annotation or automated evaluation. Scores can be numeric, categorical, boolean, or text and are assigned to traces, observations, sessions, or dataset runs.

Categories: Evaluation

Related: Score Config, Evaluator, LLM-as-a-Judge, Annotation Queue

[Learn more](evaluation/scores/data-model.md#scores)

<a id="score-config"></a>
### Score Config

A configuration defining how a score is calculated and interpreted. Includes data type, value constraints, and categories for standardized scoring.

Categories: Evaluation

Related: Score, LLM-as-a-Judge

[Learn more](evaluation/scores/data-model.md#score-config)

<a id="sdk"></a>
### SDK

Also known as: Software Development Kit

Software Development Kit. Langfuse provides native SDKs for Python and JavaScript/TypeScript that handle tracing, prompt management, and API access.

Categories: SDK

Related: Instrumentation, Flush, Public API

[Learn more](observability/sdks/overview.md)

<a id="session"></a>
### Session

A way to group related traces that are part of the same user interaction. Commonly used for multi-turn conversations or chat threads.

Categories: Observability

Related: Trace, User Tracking

[Learn more](observability/features/sessions.md)

<a id="skill"></a>
### Skill

Also known as: Agent skill, Skill management

A versioned set of agent instructions stored in Langfuse: a SKILL.md file plus optional supporting files, following the open Agent Skills format. Like prompts, skills use versions and labels, but agents load their files on demand instead of on every run.

Categories: Prompts

Related: Prompt Management, Prompt Label, Langfuse Agent Skill

[Learn more](prompt-and-skill-management/skills/overview.md)

<a id="span"></a>
### Span

Also known as: Observation Type

An observation type that represents the duration of a unit of work in a trace. The default observation type for most operations. This is not a synonym for observation — OpenTelemetry spans become Langfuse observations of any type.

Categories: Observability

Related: Observation, Trace, Generation, OpenTelemetry

[Learn more](observability/features/observation-types.md)

## T

<a id="tags"></a>
### Tags

Flexible labels that categorize and filter traces and observations. Useful for organizing by feature, API endpoint, workflow, or other criteria.

Categories: Observability

Related: Trace, Environment

[Learn more](observability/features/tags.md)

<a id="task"></a>
### Task

A function definition that processes dataset items during an experiment. The task represents the application code you want to test.

Categories: Evaluation

Related: Dataset, Dataset Item, Dataset Experiment

[Learn more](evaluation/experiments/data-model.md#task)

<a id="text-prompt"></a>
### Text Prompt

Also known as: String Prompt

A prompt type that consists of a single string. Ideal for simple use cases or when you only need a system message.

Categories: Prompts

Related: Chat Prompt, Prompt Management, Prompt Variables

[Learn more](prompt-and-skill-management/concepts.md#text-vs-chat-prompts)

<a id="token"></a>
### Token

The basic unit of text that LLMs process. Tokens can be words, parts of words, or characters depending on the model's tokenizer. Token counts determine API costs and context window limits. Langfuse tracks input and output tokens for cost monitoring and optimization.

Categories: Observability

Related: Generation, Custom Dashboards

[Learn more](observability/features/token-and-cost-tracking.md)

<a id="tool"></a>
### Tool

Also known as: Observation Type

An observation type that represents a tool call in your application, such as calling a weather API or executing a database query.

Categories: Observability

Related: Observation, Agent, Span, Agent Graph

[Learn more](observability/features/observation-types.md)

<a id="topics"></a>
### Topics

Also known as: Live map, Snapshot

An observability feature that summarizes traces per facet, embeds the summaries, and groups similar traces into named topics. A live map follows a filtered set of traces over time; a snapshot analyzes one time window once.

Categories: Observability

Related: Facet, Trace, Embedding

[Learn more](observability/features/topics.md)

<a id="trace"></a>
### Trace

A single request or operation in your LLM application. Traces contain the overall input, output, and metadata, along with nested observations that capture each step.

Categories: Observability

Related: Observation, Session, Span, Generation

[Learn more](observability/concepts.md)

<a id="tracing"></a>
### Tracing

The process of capturing structured logs of every request in your LLM application. Includes prompts, responses, token usage, latency, and any intermediate steps.

Categories: Observability

Related: Trace, Instrumentation, SDK

[Learn more](observability/overview.md)

## U

<a id="user-tracking"></a>
### User Tracking

The ability to associate traces with users via a userId. Enables per-user analytics, cost tracking, and filtering.

Categories: Observability

Related: Trace, Session

[Learn more](observability/features/user-tracking.md)
