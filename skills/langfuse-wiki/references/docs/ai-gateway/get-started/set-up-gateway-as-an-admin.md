# Set up Gateway as an admin

This page walks through how to set up the AI Gateway for your organization. Read [Core concepts](../concepts.md) first to understand how the gateway works. If you want to use the gateway with your coding agent/AI app as a user, go to [Send your first request](send-your-first-request.md).

_**Self-hosting Langfuse?** The gateway is a separate service that runs next to Langfuse. See [Self-hosting the AI Gateway](https://langfuse.com/self-hosting/configuration/ai-gateway)._

<a id="setup-steps"></a>
## Setup steps

This guide helps you set up Langfuse Gateway as an admin.

<a id="configure-the-gateway"></a>
### Configure the gateway

Go to **AI Gateway → Overview** and choose:

- the **project**, where the gateway records generations
- the [ingestion mode](../features/tracing.md#ingestion-modes): `FULL` (input and output) or `USAGE` (usage and cost only, the default). Self-hosted deployments also offer `NONE` (route without recording).

  ![Gateway setup page with the first step, choosing between the Full and Usage ingestion modes and the project to record in](../../../assets/images/docs/ai-gateway/setup-ingestion-mode.png)

<a id="add-provider-connections"></a>
### Add provider connections

On the same page, select **Add connection** and add [API keys](../concepts.md#credential-types) for model providers you’d like to use. Amazon Bedrock can also use an [IAM role](../features/models-and-providers.md#bedrock-iam-role), and Microsoft Azure can use [Microsoft Entra ID](../features/models-and-providers.md#azure-entra-id). The connection's **name** becomes the prefix of its [model IDs](../features/models-and-providers.md#model-ids).

  ![Add connection dialog with the provider, name, and secret key fields](../../../assets/images/docs/ai-gateway/setup-add-provider-credential.png)

For the providers you can add and how to point a connection at your own endpoint, see [supported providers](../features/models-and-providers.md#supported-providers) and [custom base URL](../features/models-and-providers.md#custom-base-url).

  Gateway provider connections are separate from project [LLM
  connections](../../administration/llm-connections.md), which power the Playground
  and LLM-as-a-Judge.

<a id="choose-models"></a>
### Configure model access policies (optional)

Adding your first connection creates a `Default` policy allowing all priced models for everyone. To control which models specific groups, users, or API keys can call, add or edit policies under **AI Gateway → Connections & Models → Access policies**. See [model access policies](../features/models-and-providers.md#model-access-policies).

<a id="set-spend-budgets"></a>
### Set spend budgets (optional)

Optionally set an organization budget and a default per-user budget during setup. You can add or adjust key, user, group, default, and organization limits anytime under **AI Gateway → Budgets**. See [Budgets](../features/budgets.md).

<a id="give-your-team-access"></a>
### Give your team access

Use **Notify your team** to email teammates. People who are not in the organization yet are invited with the AI Gateway role: they can call the gateway, manage their own keys, and see [analytics](../features/analytics.md) of their own usage, but can't see any projects. This role suits people who only need to call models, for example developers who use the gateway for their coding agent.

  You can change anyone's role later in the organization's members settings,
  for example to let them see their traces in the ingestion project. See [roles
  and permissions](../../administration/access-control-rbac.md) for what each role can do.

<a id="not-seeing-what-you-expected"></a>
## Not seeing what you expected?

- [Why can't I open AI Gateway pages like Connections & Models or Gateway keys?](https://langfuse.com/faq/all/ai-gateway-pages-missing)

[Ask another question](../../ask-ai.md)

<a id="next-steps"></a>
## Next steps

- [Enable users to start using Gateway](send-your-first-request.md)
