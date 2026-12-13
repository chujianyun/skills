# Alerts

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4+ |

  On Langfuse Cloud, the number of alerts per organization depends on your plan:
  **2** (Hobby), **20** (Core), **50** (Pro), and **100** (Enterprise).
  Self-hosted deployments running Langfuse v4 have no alert limit.

Alerts allow you to catch cost and quality issues before they impact your users.

You can receive notifications over Slack, page your on-call team in [PagerDuty](https://langfuse.com/integrations/other/pagerduty), trigger GitHub Actions, or call your own Webhooks.

  ![Alerts list showing severity, name, and tags for each alert](../../../assets/images/docs/monitors-list.png)

<a id="permissions"></a>
## Permissions

Project **Members**, **Admins**, and **Owners** can create alerts, configure their metrics, filters, and thresholds, and attach existing alert automations in the same project as notification channels. Members do not need Admin assistance to link an existing alert automation to an alert.

Creating, editing, or deleting the notification automations themselves requires **Admin** or **Owner** permissions. A platform team can provision these automations, and product teams with the Member role can then independently create alerts and select the existing channels. See [Access control (RBAC)](../../administration/access-control-rbac.md) for role permissions.

<a id="alert-setup"></a>
## Create an alert

Navigate to [**Alerts**](https://cloud.langfuse.com/project/~/monitors) in your project and click **New Alert**.

_[Video: Create a latency monitor](https://static.langfuse.com/docs-videos/monitors.mp4): Alerts page. Click “Create Alert”, set Measure to Latency and Aggregation to p95, enter 8000 as the ALERT threshold (milliseconds) and choose “1 hour” for Over the past. The live preview marks the threshold. The project's webhook automation is ticked under Automations; click “Create Alert” to add the monitor to the alerts list._

### Configure the metric

Choose what data the alert measures.

| Field           | Description                                                                                                                                             |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Data source** | `Observations`, `Scores (numeric)`, `Scores (categorical)`, `Scores (boolean)`, or [`Billable units`](../../administration/billable-units.md#usage-alerts) |
| **Metric**      | Aggregation + measure — e.g. `avg latency`, `count`, `p95 cost`                                                                                         |
| **Filters**     | Narrow the dataset (model name, tags, user ID, environment, Boolean value, etc.)                                                                        |

For Boolean scores, the average value is the share of scores that are `true`. Use it to alert on rates such as policy-check passes or detected hallucinations.

You can also alert on custom error signals recorded as scores by selecting the corresponding score data source and filtering for your score name.

### Set alert conditions

Choose what range you expect the metric values to fall within.

| Field                 | Description                                                                              |
| --------------------- | ---------------------------------------------------------------------------------------- |
| **Operator**          | `>`, `≥`, `<`, `≤`, `=`, `≠` — direction of the alert condition                          |
| **Alert threshold**   | Required. Crossing this value sets severity to **ALERT**.                                |
| **Warning threshold** | Optional. Crossing this value (before the alert threshold) sets severity to **WARNING**. |
| **Window**            | How far back each evaluation looks (e.g. `1 hour`, `1 day`, `1 week`)                    |

### Configure advanced settings (optional)

Choose special handling for edge cases when data is missing or when an alert stays in an unresolved state for extended periods of time.

**No-data handling** — what happens when the query returns no data:

| Mode                                    | Behavior                                                                  |
| --------------------------------------- | ------------------------------------------------------------------------- |
| **Treat missing data as `0`** (default) | Treat null as `0` and compare against thresholds                          |
| **Treat missing data as `OK`**          | Record `OK` severity; an open `WARNING` or `ALERT` resolves               |
| **Notify `NO DATA`**                    | Record `NO_DATA` severity; send a notification after a configurable delay |
| **Silence `NO DATA`**                   | Record `NO_DATA` severity; send no notification                           |
| **Keep the previous `SEVERITY`**        | Hold the previous severity; send no notification                          |

**Renotify** — whether to re-notify while severity stays elevated:

| Mode              | Behavior                                                           |
| ----------------- | ------------------------------------------------------------------ |
| `Off` (default)   | Notifies once on each severity transition                          |
| `Every N minutes` | Re-notifies every N minutes while severity persists (1–10,080 min) |

<a id="notification-channel"></a>
### Select a notification channel

Select one or more automations from the **Automations** panel. When an alert fires, Langfuse publishes the event to each selected automation, which dispatches your configured actions (Slack message, PagerDuty alert, webhook, etc.).

Members can select existing alert automations in this project. If you need a new notification channel, an Admin or Owner must [create an alert automation](#automation-setup) before you can link it here.

### Name and save

Give the alert a descriptive name (max 200 characters) and optional tags, then click **Save**. You can also leave the title blank to generate one from the alert configuration. The alert becomes **ACTIVE** immediately and schedules its first evaluation.

<a id="alert-states"></a>
## Alert states

Each alert carries a **severity** that updates after every evaluation.

| Severity  | Meaning                                                                                  |
| --------- | ---------------------------------------------------------------------------------------- |
| `UNKNOWN` | Initial state — not yet evaluated                                                        |
| `OK`      | Metric is within bounds                                                                  |
| `WARNING` | Metric crossed the warning threshold                                                     |
| `ALERT`   | Metric crossed the alert threshold                                                       |
| `NO_DATA` | Query returned no data and no-data mode is **Notify `NO DATA`** or **Silence `NO DATA`** |
| `PAUSED`  | Alert is paused; no evaluations run                                                      |

**When notifications fire:**

- Breach (`UNKNOWN | OK → WARNING | ALERT`): always notifies.
- Recovery (`WARNING | ALERT → OK`): always notifies.
- No data (`NO_DATA ↔ WARNING | ALERT | OK | UNKNOWN`): only notifies when no-data mode is **Notify `NO DATA`**.
- Sustained severity (`WARNING → WARNING`, `ALERT → ALERT`): notifies only when **Renotify** is enabled.

<a id="pause"></a>
## Pause, resume, or delete an alert

From the alert list or detail page, use the row actions menu to **Pause** or **Resume** an alert. A paused alert skips all evaluations; its severity is frozen at `PAUSED`. Resuming sets it back to `ACTIVE` and schedules the next evaluation.

To permanently remove an alert, open its detail page, click the trash icon, and confirm **Delete alert**. This action cannot be undone.

<a id="automations"></a>
## Automations

Automations route alert notifications to external systems. Each automation pairs a **trigger** (an alert severity change) with an **action** (a notification sent to an external system).

Four notification channels are available:

| Action             | What it does                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------- |
| **Slack**          | Posts a formatted alert message to a Slack channel                                                |
| **PagerDuty**      | Triggers a [PagerDuty](https://langfuse.com/integrations/other/pagerduty) alert on breach and resolves it on recovery |
| **Webhook**        | HTTP POST to your endpoint with an HMAC-signed JSON payload                                       |
| **GitHub Actions** | Fires a `workflow_dispatch` event on a GitHub repository                                          |

If you would like to see another channel added, please add to the [GitHub discussions](#gh-discussion).

<a id="automation-setup"></a>
### Create an alert automation

Requires the **Admin** or **Owner** role in the project.

1. Navigate to [**Automations**](https://cloud.langfuse.com/project/~/automations) and click **Create Automation**.
2. Select event source **Alert**.
3. Select an action type (**Slack**, **PagerDuty**, **Webhook**, or **GitHub Actions**).
4. Configure the action: provide a Slack channel, a PagerDuty routing key and region, a webhook endpoint URL, or a GitHub repository dispatch URL, event type, and personal access token.
5. Give the automation a name and click **Save**. It will appear in the [**Automations** panel](#notification-channel) when you create or edit alerts.

### Link an alert to an automation

Members, Admins, and Owners can link existing alert automations without editing the automations themselves.

1. Choose an existing alert automation in the project. If none meets your needs, ask an Admin or Owner to [create one](#automation-setup).
2. [Create a new alert](#alert-setup) or edit an existing one.
3. Select the automation from the [**Automations** panel](#notification-channel) found in the **notifications section** of the alert editor.
4. Click **Save** to link the alert to the selected automations.

An alert fires every linked automation whenever its severity transitions (see [Alert states](#alert-states)).

  After **5 consecutive delivery failures**, Langfuse automatically disables the
  automation's trigger. Re-enable it from the Automations page once the endpoint
  is restored.

<a id="automations-webhook-payload"></a>
### Webhook payload

Your endpoint receives a signed JSON body:

```json filename="alert-payload.json"
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2024-07-10T10:30:00Z",
  "type": "monitor-alert",
  "apiVersion": "v1",
  "payload": {
    "monitorId": "monitor_abc123",
    "projectId": "proj_xyz789",
    "permalink": "https://cloud.langfuse.com/project/proj_xyz789/monitors/monitor_abc123",
    "message": {
      "title": "avg latency crossed alert threshold",
      "body": "avg latency is 1234 ms (threshold: 1000 ms) over the last 1 hour"
    },
    "severity": "ALERT",
    "timestamp": "2024-07-10T10:30:00Z",
    "fromTimestamp": "2024-07-10T09:30:00Z",
    "toTimestamp": "2024-07-10T10:30:00Z",
    "view": "observations",
    "filters": [],
    "window": "1h"
  }
}
```

  The payload keeps the legacy `monitor` naming (`type`, `monitorId`,
  `permalink`) so existing integrations continue to work unchanged.

Signature verification works identically to prompt webhooks — see [Webhooks](../../prompt-and-skill-management/features/webhooks.md) for the HMAC validation code.

<a id="evaluator-alerts"></a>
## Create alerts from evaluators

Create score and cost alerts directly from evaluator pages. Langfuse prefills the metric and filters, excludes evaluator test runs, and shows alerts already connected to the evaluator.

See [Monitor evaluator results](../../evaluation/concepts.md#monitor-evaluator-results) for supported alert types, defaults, and the evaluator workflow.

<a id="gh-discussion"></a>
