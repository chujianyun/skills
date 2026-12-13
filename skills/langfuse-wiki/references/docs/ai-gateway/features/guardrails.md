# Guardrails

Guardrails inspect model requests and responses against pattern rules, external providers, or decision models to block, redact, or log sensitive content such as PII and secrets. Organization owners and admins manage guardrails under **AI Gateway → Guardrails**; other members with gateway access have a read-only view.

  ![Guardrails page with the flagged requests chart over time and a table of PII, secrets, keyword, and custom regex guardrails showing their scope, action, targets, and 7-day flagged counts](../../../assets/images/docs/ai-gateway/guardrails.png)

<a id="create-a-guardrail"></a>
## Create a guardrail

Select **Add guardrail** under **AI Gateway → Guardrails**, pick a [built-in rule](#built-in-rules) or an [external provider](#external-providers), and choose its [action](#actions), [evaluation scope](#scopes), and [targets](#targets).

An organization can have up to 20 guardrails. Creating, editing, reassigning, and deleting guardrails are recorded in the [audit log](../../administration/audit-logs.md).

<a id="actions"></a>
## Actions

Choose what happens **On match**:

| Action     | Behavior                                                                                                                        |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **Block**  | Rejects the request or response with `400` (`guardrail_blocked`). Blocked requests never reach the provider.                    |
| **Redact** | Replaces matched text with your **Replacement label** (default `[REDACTED]`) before forwarding the request or returning output. |
| **Log**    | Passes the request or response through unchanged and records the match on the generation.                                       |

When multiple guardrails apply, all of them evaluate; **Block** takes precedence over **Redact** and **Log**. Rejected calls return `400` (`guardrail_blocked`) with the guardrail name (for example, `Request blocked by guardrail "PII"`). Enforcing guardrails (**Block**, **Redact**, and Bedrock **Enforce**) also fail closed if a payload is unreadable or exceeds scan or buffer limits; see [AI Gateway errors](https://langfuse.com/faq/all/ai-gateway-error-codes) for all guardrail error codes.

  In `FULL` [ingestion mode](tracing.md#ingestion-modes),
  redacted text is replaced before the trace is captured, so scrubbed PII or
  secrets aren't stored in Langfuse. Blocked responses omit their output from
  `FULL` ingestion while still recording upstream token usage against
  [budgets](budgets.md).

<a id="scopes"></a>
## Evaluation scopes

Choose what each guardrail inspects under **Runs on**:

| Scope                     | Evaluated text                                                                                  |
| ------------------------- | ----------------------------------------------------------------------------------------------- |
| **Last turn** (default)   | Latest user turn and tool outputs since the last model reply (system prompts on the first turn) |
| **Entire input**          | All messages and system prompts in the request, including conversation history                  |
| **Output**                | Provider responses before returning them to the client                                          |
| **Last turn & output**    | Latest user turn and tool outputs, plus provider responses                                      |
| **Entire input & output** | All messages and system prompts in the request, plus provider responses                         |

**Block** only needs **Last turn** on input because every turn is checked before reaching the provider — nothing blocked is sent, so earlier turns have already passed and checking full history would permanently lock existing conversations. Use **Entire input** (or **Entire input & output**) for **Redact** rules so earlier turns aren't resent to the provider unredacted.

  When any guardrail checks **Output**, the gateway buffers the full provider
  response (including streamed SSE deltas) before returning it to the client, so
  matches spanning chunk boundaries are caught and blocked responses never leak
  partial tokens. Requests with no active output guardrail stream through
  unchanged.

<a id="built-in-rules"></a>
## Built-in rules

| Guardrail                        | Matches                                                                                                     |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **PII**                          | Emails, US SSNs and ITINs, UK NINOs, EU VAT and German tax IDs, phone numbers, cards, IBANs, and IPs        |
| **Secrets and API keys**         | Provider API keys, tokens, database connection URLs, JWTs, PEM private keys, and up to 20 prefixes          |
| **Prompt injection (heuristic)** | Instruction override, system prompt extraction, jailbreak phrases, and hidden Unicode (defaults to **Log**) |
| **Keyword list**                 | Up to 500 ASCII words or phrases (one per line, max 100 chars each), whole-word and case-insensitive        |
| **Custom regex**                 | Custom Rust regular expressions in ASCII mode (up to 500 chars)                                             |

  **Prompt injection (heuristic)** matches common prompt injection phrases
  rather than novel attacks and can flag legitimate security text. It defaults
  to **Log** so you can review matches before blocking.

<a id="external-providers"></a>
## External providers

Connect an external guardrail under **AI Gateway → Guardrails → Add guardrail → Integrations**. Enforcing external guardrails (**Block**, or Bedrock **Enforce**) fail closed on provider errors, rate limits, or timeouts (3 seconds by default), returning `429` or `503` so unscreened traffic doesn't pass through.

| Integration                             | Actions              | Regions / connection                                                                                              |
| --------------------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| [Amazon Bedrock](#amazon-bedrock)       | **Enforce**, **Log** | Any AWS region                                                                                                    |
| [OpenAI Moderation](#openai-moderation) | **Block**, **Log**   | **US** (`api.openai.com`, default), **EU** (`eu.api.openai.com`)                                                  |
| [Lakera Guard](#lakera-guard)           | **Block**, **Log**   | **EU** (`eu.api.lakera.ai`, default), **US** (`us.api.lakera.ai`), **Singapore** (`ap-southeast-1.api.lakera.ai`) |
| [Decision model](#decision-model)       | **Block**, **Log**   | Existing OpenAI or Vercel AI Gateway connection                                                                   |

Missing a guardrail? [Request a new guardrail](#request-guardrail) in GitHub Discussions.

<a id="decision-model"></a>
### Decision model

Evaluates up to 20 yes/no questions using a decision model on an enabled OpenAI or Vercel AI Gateway [connection](models-and-providers.md) (no separate API key needed), triggering **Block** or **Log** when any question meets its threshold. Set a probability threshold on each question. Before you save, enter sample prompts in the dialog's test panel to see each question's probability and whether the guardrail would trigger.

Requests over 1 MiB, or guardrails whose connection or model is later disabled or deleted, fail closed for **Block** rules.

  ![Decision-model guardrail dialog showing a prompt-injection and off-topic check on typesafe-ai/jev with thresholds and test results in the side panel](../../../assets/images/docs/ai-gateway/decision-model-guardrail.png)

<a id="targets"></a>
## Targets

Under **Applies to**, assign a guardrail to **Everyone** in the organization or to up to 100 specific [groups](#group-targets), users, and [gateway API keys](authentication.md). Select multiple rows in the table to update targets or delete guardrails in bulk.

<a id="group-targets"></a>
### Group targets

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Available |

Assigning a guardrail to an [organization group](../../administration/scim-and-org-api.md#scim-groups) applies it to all requests made with user keys of its members. [Service account keys](authentication.md#key-types) aren't bound to a user, so group targets don't apply to them. Members who can't manage the gateway see targeted groups redacted as `Group` in the read-only view.

<a id="monitoring"></a>
## Flagged requests and traces

The **Flagged requests** chart on **AI Gateway → Guardrails** plots matches over time; select table rows to break the chart down by guardrail. Selecting a guardrail's **Flagged 7d** count opens its matching traces in the ingestion project. Both require `USAGE` or `FULL` [ingestion mode](tracing.md#ingestion-modes).

Generations that pass through with a **Redact** or **Log** match get level `WARNING`, and blocked calls get level `ERROR`. Matched generations carry these metadata keys:

| Metadata key                          | Value                                                                    |
| ------------------------------------- | ------------------------------------------------------------------------ |
| `langfuse.gateway.guardrails.outcome` | Highest-severity action across the exchange: `block`, `redact`, or `log` |
| `langfuse.gateway.guardrails.<id>`    | Highest-severity action for that guardrail: `block`, `redact`, or `log`  |

<a id="faq"></a>
## FAQ

<a id="supported-endpoints"></a>
### Which endpoints run request and response guardrails?

Request guardrails run on every model-call POST [endpoint](rest-api.md#routes).

Response guardrails run on successful (`2xx`) JSON and SSE responses from `/openai/v1/responses`, `/openai/v1/chat/completions`, and `/anthropic/v1/messages`, inspecting assistant text, refusals, thinking or reasoning blocks, and tool call arguments. Decisions, Embeddings, Responses compaction, and `count_tokens` skip response guardrails.

<a id="redact-fail-closed"></a>
### When does a Redact guardrail block instead of redacting?

- **Signed Anthropic thinking blocks:** Modifying signed `thinking` blocks invalidates their provider signature on later turns, so a **Redact** (or Bedrock **Enforce**) match inside signed thinking fails closed with `400` (`guardrail_blocked`). **Log** guardrails pass through unchanged.
- **JSON-encoded tool call arguments:** If replacing a matched span in tool call arguments would produce invalid JSON, the response fails closed with `400` (`guardrail_blocked`).

<a id="size-limits"></a>
### What are the size limits for guardrail scanning?

- Built-in regex guardrails scan up to 1 MiB of extracted text per scope by default (configurable on self-hosted gateways via `LANGFUSE_AI_GATEWAY_GUARDRAIL_MAX_SCAN_BYTES`).
- Response guardrails buffer up to 8 MiB for JSON responses and 32 MiB for streamed SSE responses.
- Exceeding these limits fails closed for enforcing guardrails (`413` `guardrail_input_too_large` on requests, `502` `guardrail_response_too_large` on responses); **Log**-only guardrails record a match and let traffic through.

<a id="amazon-bedrock"></a>
### How do Amazon Bedrock guardrails work?

Calls [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) (`ApplyGuardrail`) using a Bedrock API key or an [IAM role](models-and-providers.md#bedrock-iam-role) (`bedrock:ApplyGuardrail` permission), blocking or anonymizing matched text in **Enforce** mode. For IAM role setup, select **IAM role** when creating or editing the guardrail under **AI Gateway → Guardrails** to copy its unique external ID and enter your **Role ARN**. Use **Last turn** (or **Last turn & output**) rather than **Entire input**, because Bedrock enforces per-request size and text-unit limits and bills per text unit.

<a id="openai-moderation"></a>
### How does OpenAI Moderation work?

Calls OpenAI's free [Moderation API](https://platform.openai.com/docs/guides/moderation) (`POST /v1/moderations`, `omni-moderation-latest`) to flag harassment, hate, self-harm, sexual, violent, and illicit content. Scans text only (not images). The **EU** region requires an API key from an OpenAI project with [EU data residency](https://platform.openai.com/docs/guides/data-residency).

<a id="lakera-guard"></a>
### How does Lakera Guard work?

Calls [Lakera Guard](https://docs.lakera.ai/docs/api/guard) (`POST /v2/guard`) across [Lakera's processing regions](https://docs.lakera.ai/docs/data-regions) to flag prompt attacks, harmful content, PII, and malicious links. A [Lakera project](https://docs.lakera.ai/docs/projects) must be in **Enforce** mode for matches to trigger (Detect mode always returns `flagged: false`); without a **Project ID**, Lakera's default policy applies. The gateway preserves chat roles (`system`, `user`, `assistant`, `tool`) so Lakera trusts system prompts and screens tool outputs as untrusted, and caps requests at 1 MiB (larger payloads fail closed).

[Ask another question](../../ask-ai.md)

<a id="request-guardrail"></a>
## Request a new guardrail

We use GitHub Discussions to track interest in new AI Gateway guardrails. Upvote an existing request or add a new one below.
