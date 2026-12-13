# Models and providers

Organization owners and admins control which models people and API keys can call using model access policies. This page explains where the model list comes from, how access policies work, and which model ID to send.

  ![Connections & Models page on the Models tab showing models for one connection with routes, per-million token prices, an Access column, an Available filter, and Custom model and Refresh buttons](../../../assets/images/docs/ai-gateway/models-manage.png)

<a id="supported-providers"></a>
## Supported providers

| Provider                                                                           | Authentication                                                                                      | API formats                                                                                                                                   |
| ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| [OpenAI](https://openai.com)                                                       | API key                                                                                             | OpenAI Responses, OpenAI Chat Completions, OpenAI Decisions, OpenAI Embeddings                                                                |
| [Anthropic](https://www.anthropic.com)                                             | API key                                                                                             | Anthropic Messages                                                                                                                            |
| [Alibaba Cloud](https://www.alibabacloud.com/help/en/model-studio/) (Model Studio) | API key                                                                                             | OpenAI Responses, OpenAI Chat Completions, Anthropic Messages, OpenAI Embeddings, see [Alibaba Cloud setup](#alibaba-cloud)                   |
| [Amazon Bedrock](https://aws.amazon.com/bedrock/)                                  | Bedrock API key, [IAM role](#bedrock-iam-role)                                                      | Anthropic Messages for Claude models; OpenAI Responses or Chat Completions for other models                                                   |
| [Google AI Studio](https://aistudio.google.com)                                    | API key                                                                                             | OpenAI Chat Completions, OpenAI Embeddings                                                                                                    |
| [Google Vertex AI](https://cloud.google.com/vertex-ai)                             | [Google Cloud service account key](https://cloud.google.com/iam/docs/keys-create-delete) (JSON)     | OpenAI Chat Completions for Gemini and open models, see [Vertex AI models](#vertex-models)                                                    |
| [Microsoft Azure](https://ai.azure.com) (Microsoft Foundry)                        | API key, [Microsoft Entra ID](#azure-entra-id) (service principal; managed identity on self-hosted) | Anthropic Messages for Claude models; OpenAI Chat Completions and OpenAI Embeddings for other models, plus OpenAI Responses for OpenAI models |
| [OpenRouter](https://openrouter.ai)                                                | API key                                                                                             | OpenAI Responses, OpenAI Chat Completions, Anthropic Messages, OpenAI Embeddings                                                              |
| [Vercel AI Gateway](https://vercel.com/ai-gateway)                                 | API key                                                                                             | OpenAI Responses, OpenAI Chat Completions, Anthropic Messages, OpenAI Decisions, OpenAI Embeddings                                            |
| [xAI](https://x.ai)                                                                | API key                                                                                             | OpenAI Responses, OpenAI Chat Completions                                                                                                     |

Missing a provider? [Request a new provider](#request-provider) in GitHub Discussions.

<a id="available-models"></a>
## Available models

Under **AI Gateway → Connections & Models → Models**, anyone with gateway access (including Viewers and the AI Gateway role) can see which models each connection offers and which ones they can call under active [model access policies](#model-access-policies). Once [virtual models](virtual-models.md) are configured, you can also select **Virtual models** in the **Connection** filter to view `route:<slug>` IDs, routing summaries, and access.

The gateway discovers models from each connection's `/models` endpoint, alongside any custom models added by an admin. Models that only serve OpenAI Decisions or OpenAI Embeddings show a **Decisions** or **Embeddings** badge. Organization owners and admins can also add custom models, manage [model prices](../../observability/features/token-and-cost-tracking.md), and select **Refresh** to fetch the connection's current model list from the provider.

  If a provider rejects a connection's API key during model discovery, for example
  because the key was rotated, the connection is marked as failing and the
  gateway stops routing to it. Update the key or select **Retry** in
  **AI Gateway → Connections & Models → Connections** to restore it.

<a id="model-access-policies"></a>
## Model access policies

Organization owners and admins manage model access under **AI Gateway → Connections & Models → Access policies** (hidden from other roles). An organization can have up to 50 policies, and creating, editing, reassigning, and deleting policies are recorded in the [audit log](../../administration/audit-logs.md).

  ![Connections & Models page on the Access policies tab listing the Default policy for Everyone (default) alongside custom policies for Engineering and Platform Infra with their Request options](../../../assets/images/docs/ai-gateway/access-policies.png)

- **Default policy:** Adding your organization's first connection creates a `Default` policy allowing all priced models (`*`, with **Only allow models with a price** enabled) for **Everyone (default)**. At most one policy can apply to **Everyone (default)**; deleting it leaves callers without a matching custom policy with no model access.
- **Custom policies and precedence:** Assign a custom policy under **Applies to** to up to 100 specific [groups](#group-policies), users, or [gateway API keys](authentication.md). Matching custom policies **replace** the **Everyone (default)** policy and are combined (unioned) when multiple match. Callers with no matching custom policy inherit **Everyone (default)**.

Patterns under **Models** match the [model ID](#model-ids) `<connection>:<model>` or [virtual model](virtual-models.md) ID `route:<slug>`, ignoring case, with `*` as a wildcard and a leading `-` to exclude. Every policy needs at least one include pattern (such as `*`):

| Patterns                                          | The policy allows                                                                  |
| ------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `openai-prod:*`                                   | Every model offered by the `openai-prod` connection                                |
| `route:*`, `route:coding`                         | All [virtual models](virtual-models.md), or a specific one     |
| `*`, `-*opus*`                                    | Every model across all connections except models containing `opus`                 |
| `openai-prod:o3*`, `anthropic-prod:claude-opus-*` | Matching `o3` models on `openai-prod` and `claude-opus` models on `anthropic-prod` |

  ![Add access policy dialog showing Name, Models, Only allow models with a price, Request options collapsed, and Applies to](../../../assets/images/docs/ai-gateway/access-policy-dialog.png)

  Patterns refer to connections by name. Renaming a connection updates patterns
  that start with its exact name in both access policies and API keys, but not
  patterns with a wildcard in the connection part, such as `open*:*`.

<a id="request-options"></a>
### Request options

Under **Request options** in the policy dialog, you can disallow provider fast mode (**Allow fast mode**) and cap reasoning effort (**Limit reasoning level**) for models matched by that policy.

  ![Add access policy dialog with Request options expanded, showing Allow fast mode turned off and Limit reasoning level enabled with High selected](../../../assets/images/changelog/2026-12-07-ai-gateway-policy-request-options.png)

The gateway checks explicit request parameters only; requests that omit fast mode or reasoning effort pass unchanged. When multiple policies match the same caller and model, the most permissive option wins (fast mode allowed if any policy allows it, highest reasoning cap, or no cap). Violations fail before reaching the provider with HTTP `400` (`reasoning_level_not_allowed` or `fast_mode_not_allowed`).

**Checked parameters and token budget mapping**

- **Fast mode:** `service_tier` (`fast`, `priority`, `ultrafast`) on [OpenAI](https://developers.openai.com/api/docs/guides/fast-mode) and [Gemini](https://ai.google.dev/gemini-api/docs/openai); `speed: "fast"` on [Anthropic](https://platform.claude.com/docs/en/build-with-claude/fast-mode).
- **Reasoning level:** `reasoning.effort` ([OpenAI](https://developers.openai.com/api/docs/guides/reasoning)), `reasoning_effort` ([Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)), `reasoning.max_tokens` ([OpenRouter](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)), `extra_body.google.thinking_config` ([Gemini](https://ai.google.dev/gemini-api/docs/openai)), `thinking_budget` ([Alibaba Cloud](https://www.alibabacloud.com/help/en/model-studio/deep-thinking)), and `output_config.effort` / `thinking.budget_tokens` ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/effort), [extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)).
- **Token budgets:** `0` = disabled, `1`–`1,024` = **Low**, `1,025`–`8,192` = **Medium**, `8,193`–`24,576` = **High**, above `24,576` (or negative) = **Max**.

<a id="group-policies"></a>
### Group policies

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Available |

Assigning a policy to an [organization group](../../administration/scim-and-org-api.md#scim-groups) applies it to all user keys of its members. [Service account keys](authentication.md#key-types) aren't bound to a user, so group policies don't apply to them; target the service account key directly or rely on **Everyone (default)**.

<a id="model-ids"></a>
## Model IDs

Model IDs have the form `<connection>:<model>`, for example `openai-prod:<model>` or `openrouter:openai/<model>`. The prefix is the name of the provider connection that serves the request, and `<model>` uses that provider's own naming. This form works for every provider and is the only way to choose between connections that offer the same model. Renaming a connection changes its prefix, so update clients that use the old IDs.

[Virtual models](virtual-models.md) use the `route:<slug>` prefix (for example `route:coding`) to load balance across connections and fall back across steps. `route` is reserved and cannot be used as a connection name.

Coding agents that send plain model names also work for OpenAI (`gpt-`, `codex-`, `ft:`, and `text-embedding-` on `/openai/v1/embeddings`) and Anthropic (`claude-`) models. The gateway then uses the oldest OpenAI or Anthropic connection that supports the request's API format and allows the model under the caller's policies and key patterns. Connections to other providers, such as OpenRouter or Amazon Bedrock, are never used for plain model names.

  Direct `<connection>:<model>` requests go to one connection and are not
  retried elsewhere. For weighted load balancing and automatic fallbacks across
  connections and providers, use a [virtual
  model](virtual-models.md).

<a id="restrict-models-per-key"></a>
## Restrict models per API key

You can further limit each [gateway API key](authentication.md) under **Models** when you create a key, or select **Edit key** in **AI Gateway → Gateway keys** to change its patterns later.

Key patterns only narrow what the caller's [model access policies](#model-access-policies) already allow; they never grant access to a blocked model. They use the same `<connection>:<model>` and `route:<slug>` wildcard and `-` exclude syntax, except that a key without include patterns (such as `-openrouter:*`, or no patterns at all) allows every model permitted by the caller's policies that isn't excluded.

<a id="advanced-connection-settings"></a>
## Advanced connection settings

Most connections don't need these. Use them when you add or edit an OpenAI, Anthropic, or OpenRouter connection and want to pick a regional endpoint, send requests through your own endpoint, or attach extra HTTP headers.

<a id="custom-base-url"></a>
### Custom base URL

OpenAI, Anthropic, and OpenRouter connections can send requests to another endpoint that serves the same API, such as a regional data-residency endpoint or an internal LLM proxy. When you add or edit the connection, set **API Base URL** under **Show advanced settings**. OpenAI connections include regional data-residency presets alongside **Custom URL**.

- End the URL at the API version, for example `https://llm.example.com/v1`. Anthropic URLs get `/v1` appended if it's missing. Query strings, fragments, and `{model}` aren't supported.
- Changing the base URL of a saved connection requires its API key and extra header values again.

  On Langfuse Cloud, the base URL must use HTTPS and can't point to a private
  network address. On self-hosted Langfuse, private addresses are blocked
  unless you allow them, see [Gateway to LLM
  providers](https://langfuse.com/self-hosting/configuration/ai-gateway#gateway-to-providers).

<a id="extra-headers"></a>
### Extra headers

The same connections can send extra HTTP headers with every request, for example to authenticate with your proxy or tag traffic. Add them under **Show advanced settings**.

- Headers that carry the provider API key or control the HTTP connection can't be set: `Authorization`, `x-api-key`, `Host`, `Connection`, `Content-Length`, `Transfer-Encoding`, `Accept-Encoding`, and other hop-by-hop or `Proxy-*` headers.
- Values are stored encrypted and aren't shown again. Leave a value blank to keep the stored one.

<a id="troubleshooting-and-faq"></a>
## Troubleshooting and FAQ

<a id="new-models"></a>
### Why can't I call a new model?

A newly released model is available when it matches your active [model access policies](#model-access-policies) (for example `*` or `openai-prod:gpt-*`), isn't excluded by your key's [model patterns](#restrict-models-per-key), and has a Langfuse or organization [price](../../observability/features/token-and-cost-tracking.md) if your policy has **Only allow models with a price** enabled (the `Default` policy does). Select **Refresh** under **AI Gateway → Connections & Models → Models** if the model doesn't appear in the list yet.

<a id="bedrock-models"></a>
### Why doesn't my Amazon Bedrock connection list any models?

A Bedrock connection takes an AWS region and either an [Amazon Bedrock API key](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html) or an [IAM role](#bedrock-iam-role). To list models, the credentials need the `bedrock:ListFoundationModels` and `bedrock:ListInferenceProfiles` permissions. Otherwise, add custom models to the connection on its models page. For [cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html), use the inference profile ID as the model, for example `bedrock-prod:global.<bedrock-model-id>`.

<a id="bedrock-iam-role"></a>
### How do I authenticate Amazon Bedrock with an IAM role?

Organization owners and admins can authenticate an Amazon Bedrock connection or [Bedrock guardrail](guardrails.md#amazon-bedrock) by letting Langfuse assume an IAM role in your AWS account instead of storing a Bedrock API key.

1. Open the Bedrock connection under **AI Gateway → Connections & Models → Connections** (or the Bedrock guardrail under **AI Gateway → Guardrails**), pick the **AWS region**, set **Authentication method** to **IAM role**, and copy the **Langfuse cross-account role** ARN and **External ID** shown in the dialog. Each connection or guardrail gets its own external ID, which stays the same if you change the role ARN later.
2. In AWS IAM, create a role in the same AWS partition as your selected region with this trust policy:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Principal": { "AWS": "<langfuse-cross-account-role-arn>" },
         "Action": "sts:AssumeRole",
         "Condition": {
           "StringEquals": { "sts:ExternalId": "<external-id>" }
         }
       },
       {
         "Effect": "Allow",
         "Principal": { "AWS": "<langfuse-cross-account-role-arn>" },
         "Action": ["sts:TagSession", "sts:SetSourceIdentity"]
       }
     ]
   }
   ```

   To reuse one role across multiple Bedrock connections or guardrails, pass their external IDs as an array under `StringEquals`: `"sts:ExternalId": ["<external-id-1>", "<external-id-2>"]`.

3. Attach the required permissions policy (include both if one role serves connections and guardrails):
   - **Bedrock connections:** `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream`, plus `bedrock:ListFoundationModels` and `bedrock:ListInferenceProfiles` to list models automatically (optional if you add custom models manually).
   - **Bedrock guardrails:** `bedrock:ApplyGuardrail`.
4. Paste the role's ARN (for example `arn:aws:iam::123456789012:role/LangfuseGatewayBedrock`) into **Role ARN** in Langfuse and save.

  On self-hosted deployments, set
  [`LANGFUSE_CROSS_ACCOUNT_ROLE_ARN`](https://langfuse.com/self-hosting/configuration#cross-account-role)
  on the web container to enable IAM role authentication. Without it, the **IAM
  role** option is disabled.

<a id="azure-models"></a>
### Why doesn't my Microsoft Azure connection list any models?

A Microsoft Azure connection takes the name of a [Microsoft Foundry](https://ai.azure.com) resource, for example `my-resource` for `https://my-resource.services.ai.azure.com`, an API key or [Microsoft Entra ID credentials](#azure-entra-id), and an optional Foundry project name. Requests name a deployment, so the connection's models are the deployments of its project, for example `azure-prod:<deployment-name>`.

  Without a project name, the gateway lists the resource's default project,
  which not every resource has. Deployments on connected resources aren't
  listed. If the deployments can't be listed, add the deployment names as
  custom models to the connection on its models page.

<a id="azure-entra-id"></a>
### How do I authenticate Microsoft Azure with Microsoft Entra ID?

Organization owners and admins can authenticate a Microsoft Azure connection (`*.services.ai.azure.com`) with Microsoft Entra ID instead of an API key. Langfuse requests short-lived bearer tokens with the `https://ai.azure.com/.default` scope.

**Service principal** works on Langfuse Cloud and self-hosted deployments:

1. In the Azure portal, open **Microsoft Entra ID → App registrations → New registration**, create an app, and copy its **Directory (tenant) ID** and **Application (client) ID**.
2. Open **Certificates & secrets → Client secrets → New client secret** and copy the secret **Value**.
3. Open your Microsoft Foundry project, go to **Access control (IAM) → Add role assignment**, and assign the **Foundry User** role to that app registration.
4. In Langfuse, open the Microsoft Azure connection under **AI Gateway → Connections & Models → Connections**, set **Authentication method** to **Service principal**, enter the **Tenant ID**, **Client ID**, and **Client secret**, and save.

  On self-hosted deployments running on Azure, you can also use **Managed
  identity** (Azure managed identity or AKS workload identity) with no stored
  secret. Set
  [`LANGFUSE_AI_GATEWAY_AZURE_MANAGED_IDENTITY_ENABLED=true`](https://langfuse.com/self-hosting/configuration/ai-gateway#configuration)
  on the web container, assign **Foundry User** to the deployment's identity on
  the Foundry project, and optionally enter a **User-assigned client ID**.
  Managed identity is available only for `*.services.ai.azure.com` hosts.

If connection testing fails right after setup:

- **`PermissionDenied` or `403`:** Azure RBAC assignments can take a few minutes to propagate. Wait and select **Test** again, which requests a fresh token instead of reusing a cached one.
- **`401` audience mismatch:** Check that your connection targets a Microsoft Foundry (`*.services.ai.azure.com`) resource, which accepts tokens for `https://ai.azure.com/.default`.

<a id="vertex-models"></a>
### Which Google Vertex AI models can I call?

A Google Vertex AI connection takes a [service account key](https://cloud.google.com/iam/docs/keys-create-delete) (JSON) with the Vertex AI User role and a location: `global`, multi-region `us` or `eu`, or a single region such as `us-central1`. The gateway calls Vertex AI's OpenAI-compatible Chat Completions endpoint, so it supports the models served there: Gemini and the open models Google hosts, such as Llama, DeepSeek, Qwen, and gpt-oss.

The connection lists Gemini models as `google/<model>`, for example `vertex-prod:google/<model>`. Add open models as custom models on the connection's models page, using their Vertex AI model ID, for example `<publisher>/<model>`.

  Claude on Vertex AI isn't served by the Chat Completions endpoint, so a Vertex
  AI connection can't call Claude models.

<a id="alibaba-cloud"></a>
### How do I set up an Alibaba Cloud connection?

Before adding an Alibaba Cloud (Model Studio) connection, finish Alibaba Cloud account verification and add a payment method so inference works. Standard models require no separate deployment.

Create a region-specific pay-as-you-go API key (`sk-...`) in [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/get-api-key). Token Plan and Coding Plan keys (`sk-sp-...`) aren't supported. Copy your [Workspace ID](https://www.alibabacloud.com/help/en/model-studio/obtain-the-app-id-and-workspace-id) from the Model Studio console to use a workspace-dedicated host ([regions and endpoints](https://www.alibabacloud.com/help/en/model-studio/regions)); it's required for Germany (Frankfurt) and Japan (Tokyo), and optional for regions with a legacy DashScope host:

| Region              | Region ID        | Workspace-dedicated host                          | Legacy DashScope host                |
| ------------------- | ---------------- | ------------------------------------------------- | ------------------------------------ |
| Singapore (default) | `ap-southeast-1` | `<workspace-id>.ap-southeast-1.maas.aliyuncs.com` | `dashscope-intl.aliyuncs.com`        |
| US (Virginia)       | `us-east-1`      | `<workspace-id>.us-east-1.maas.aliyuncs.com`      | `dashscope-us.aliyuncs.com`          |
| Germany (Frankfurt) | `eu-central-1`   | `<workspace-id>.eu-central-1.maas.aliyuncs.com`   | Not supported                        |
| Japan (Tokyo)       | `ap-northeast-1` | `<workspace-id>.ap-northeast-1.maas.aliyuncs.com` | Not supported                        |
| China (Hong Kong)   | `cn-hongkong`    | `<workspace-id>.cn-hongkong.maas.aliyuncs.com`    | `cn-hongkong.dashscope.aliyuncs.com` |
| China (Beijing)     | `cn-beijing`     | `<workspace-id>.cn-beijing.maas.aliyuncs.com`     | `dashscope.aliyuncs.com`             |

Connections discover active text, reasoning, vision, and text-embedding models (Qwen and hosted third-party models). Retired models and Model Studio decision models aren't listed.

  Langfuse includes default Singapore (International) USD prices for 32 current
  Qwen text and embedding models ([Model Studio
  pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing)).
  Prices vary by region and deployment scope, and hosted third-party models have
  no default prices yet. Add or override custom [model
  prices](../../observability/features/token-and-cost-tracking.md) when needed.

[Ask another question](../../ask-ai.md)

<a id="request-provider"></a>
## Request a new provider

We use GitHub Discussions to track interest in new AI Gateway providers. Upvote an existing request or add a new one below.
