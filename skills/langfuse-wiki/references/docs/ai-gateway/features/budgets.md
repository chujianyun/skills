# Budgets

Budgets are spend limits: they cap what gateway traffic may cost in USD. Once a budget is reached, the gateway rejects new requests until the budget resets. Requests that are already in flight still complete.

You manage budgets under **AI Gateway → Budgets**.

  ![Budgets page with the organization budget, spend over time, and a table of gateway keys with their spend against each budget](../../../assets/images/docs/ai-gateway/budgets.png)

<a id="set-a-budget"></a>
## Configure budgets

Select **Add budget** under **AI Gateway → Budgets**, edit a row in the **Users**, **Groups**, or **API keys** table, or set a budget when you [create a key](authentication.md#create-a-key). [Show traces](authentication.md#show-traces) on a user or key row opens its traces.

| Budget                                 | Caps                                             | Who can set it                                    |
| -------------------------------------- | ------------------------------------------------ | ------------------------------------------------- |
| API key                                | One gateway key                                  | Admins and owners, and any user on their own keys |
| User                                   | All gateway keys of one user                     | Admins and owners                                 |
| [Group total](#group-budgets)          | Combined gateway spend of all members in a group | Admins and owners                                 |
| [Group member default](#group-budgets) | Each group member without a custom user budget   | Admins and owners                                 |
| Default                                | Each key or user without its own budget          | Admins and owners                                 |
| Organization                           | All gateway spend of the organization            | Admins and owners                                 |

A request counts against every budget that applies to it: its key's budget, its user's active budget, all matching group totals, and the single organization budget. Whichever is reached first blocks the request.

- **Reset intervals:** Budgets reset daily (00:00 UTC), weekly (Monday), monthly (on the 1st), or never (default) and count spend from when they are set. Changing the amount keeps current spend; changing the reset interval starts counting again.
- **Default budgets:** Admins and owners can set one default for keys (including service account keys) and one for users from the **API keys** and **Users** tables. Each key or user counts its own spend against the default, not a shared pool. A custom budget replaces the default; removing it restores the default.

  Spend is calculated from model prices, so a key with a budget can only call
  models that Langfuse has a
  [price](../../observability/features/token-and-cost-tracking.md) for (or
  providers that report billed cost). For routed traffic, see [virtual model
  pricing and budgets](virtual-models.md#access-and-budgets).

<a id="group-budgets"></a>
### Group budgets

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Available |

Organization admins and owners can set two independent budgets per [organization group](../../administration/scim-and-org-api.md#scim-groups) under **AI Gateway → Budgets → Groups**:

- **Group total:** Caps combined spend across all members of the group. Every matching group total applies when a user belongs to multiple groups.
- **Member default:** Sets a per-member user budget for members without a custom user budget. Across multiple groups, the most permissive one wins: recurring intervals (**Daily**, **Weekly**, **Monthly**) outrank **Never**, and within those the higher 30-day equivalent allowance wins (**Monthly** > **Weekly** > **Daily** on ties).

User-level precedence is: custom user budget, then winning group member default, then the organization's default user budget. Group budgets don't apply to [service account keys](authentication.md#key-types).

<a id="reset-a-budget"></a>
### Reset a budget

Select **Reset budget** from a user or API key row menu on **AI Gateway → Budgets** (or **AI Gateway → Gateway keys**), or **Reset group budget** / **Reset member default** on a group. Resetting zeroes current-period spend immediately while keeping the limit, reset interval, and alert thresholds intact, so alerts can fire again. **Reset member default** resets spend for all members using that group's member default.

Admins and owners can reset any budget except the organization budget; users can reset budgets on their own API keys. Resets are recorded in the [audit log](../../administration/audit-logs.md).

  Resetting a user or key that inherits a default budget or [group member
  default](#group-budgets) creates a custom budget at the current limit, so
  later changes to that default no longer apply.

<a id="alerts-and-enforcement"></a>
## Alerts and enforcement

<a id="email-alerts"></a>
### Email alerts

Under **Email alerts** on any budget, select which thresholds send an email: **85%**, **95%**, or **100%** (new budgets select **100%** by default).

| Budget               | Recipients                                |
| -------------------- | ----------------------------------------- |
| API key              | Key owner and organization owners         |
| Default key          | Key owner and organization owners         |
| User                 | The user and organization owners          |
| Default user         | The user and organization owners          |
| Group total          | Organization owners                       |
| Group member default | The affected user and organization owners |
| Organization         | Organization owners                       |

Each threshold emails once per reset period. If one request crosses multiple thresholds, only the highest newly crossed threshold sends an email. Changing only alert thresholds doesn't re-send alerts already sent in the current period.

  On self-hosted Langfuse, budget emails require [transactional
  emails](https://langfuse.com/self-hosting/configuration/transactional-emails).

<a id="budget-reached"></a>
### When a budget is reached

The gateway responds with `429` and the error code `spend_limit_exceeded`, naming the budget in the message (for example, `This key's user has spent $12.00 of its $10.00 monthly budget.`). See [AI Gateway errors](https://langfuse.com/faq/all/ai-gateway-error-codes) for all error codes.

To unblock a user or key before its next scheduled reset, [reset its budget](#reset-a-budget) or raise its limit.

<a id="faq"></a>
## FAQ

<a id="cancelled-requests"></a>
### Do cancelled or interrupted requests count toward budgets?

Yes. Cancelled and interrupted requests still count toward your budgets and appear in traces and analytics:

- **Non-streaming requests:** Your budget reflects the full provider-reported cost, because providers still bill non-streaming calls after a client disconnects.
- **Streaming requests:** On disconnect, the gateway stops the upstream stream. If a stream ends before final usage arrives, your budget counts any reported tokens plus an estimate based on the text sent and streamed so far.

Generations that use an estimate are marked with `langfuse.gateway.usage.estimated = true` in metadata. Estimates cover text only, so media or server-stored context may show lower spend than your provider invoice.

[Ask another question](../../ask-ai.md)
