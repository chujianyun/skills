# Billable Units

Langfuse [pricing](https://langfuse.com/pricing) counts [traces and observations](../observability/concepts.md#observations-and-traces), [scores](../evaluation/scores/data-model.md#scores), and [facet results](../observability/features/topics.md#models-and-costs) in each billing period.

`Units` = `Traces` + `Observations` + `Scores` + `Facet results`

On Langfuse Cloud, use the [pricing calculator](https://langfuse.com/pricing#pricing-calculator) to estimate your monthly costs. Self-hosted Langfuse (OSS) is free under the MIT license, with no usage-based billing; for self-hosted Enterprise, billable units are one component of the pricing. Unit counts also help you estimate data volume when sizing a self-hosted deployment.

<a id="monitor-usage"></a>
## Monitor usage

The organization view shows all four unit types across projects. Within a project, dashboards, alerts, and the Metrics API count them as one billable units metric.

Start with the organization overview when investigating a usage increase, then open the relevant project's dashboard for more detail. If you already know which project to inspect, go directly to its dashboard.

<a id="monitor-organization-usage"></a>
### Compare usage across projects

In **Organization Settings**, open the page for your deployment. Its **Usage breakdown** chart shows unit counts across all projects in the organization.

| Deployment     | Page        | Required organization role |
| -------------- | ----------- | -------------------------- |
| Langfuse Cloud | **Billing** | Owner                      |
| Self-hosted    | **Usage**   | Owner or Admin             |

  ![Organization usage breakdown showing daily unit counts stacked by project, with By project and By type controls, a date range selector, and CSV download](../../assets/images/changelog/2026-10-06-organization-usage-breakdown.png)

- **Select a time range.** Presets span **Past 1 day** through **Past 1 year**, with hourly, daily, weekly, or monthly buckets chosen automatically. All buckets use UTC.
- **Choose a grouping.** Select **By project** to see which projects are driving a usage spike, or **By type** to compare traces, observations, scores, and facet results.
- **Export the data.** Use **Download as CSV** for offline analysis or allocating usage across teams. Each row represents a time bucket, project, and unit type.

  Custom date ranges can cover up to one year.

<a id="project-usage"></a>
### Inspect usage within a project

Open a project, go to **Dashboards**, and create a [widget](../metrics/features/custom-dashboards.md) with the **Billable Units** data source. It counts units for that project only; break it down by **Unit type** or **Environment** to see what drives usage. To pull the same numbers into your own reporting, query the `billable-units` view of the [Metrics API](../metrics/features/metrics-api.md#v2).

To estimate monthly usage, select the last 30 days. For example, a project with 20,070 traces, 119,500 observations, 561 scores, and 2,000 facet results used **142,131 billable units** in that period.

Units are counted when Langfuse ingests them, so deleting data or data retention does not lower them. A unit counts once in every time bucket it receives data in, so totals can differ slightly from your invoice, which counts a unit again only after 24 hours.

<a id="usage-alerts"></a>
## Alert on usage

Create an [alert](../observability/features/alerts.md) with the **Billable units** data source to get notified in Slack, PagerDuty, or a webhook when a project's units in a window cross a threshold.

On Langfuse Cloud, you can also configure [spend alerts](spend-alerts.md) to receive email notifications when your organization's bill crosses a monetary threshold.

## FAQ

### How can I track my usage in Langfuse Cloud?

Follow the [usage monitoring flow](#monitor-usage) above to start with an organization overview or inspect an individual project.

### Do units created by Langfuse features count toward billable units?

Yes. Traces, observations, and scores count whether your application sends them or Langfuse features such as LLM-as-a-Judge, Annotation Queues, or experiments create them. Topics usage comes from [analyzing traces for the selected facets](../observability/features/topics.md#models-and-costs). Reusing the results to refresh a map adds zero units.

### When can the same trace produce another Topics unit?

Reusing a stored facet result in another map adds zero units. If Topics analyzes the trace again, billing checks the facet and its version. Within a project, the same trace and facet version count once in an hourly billing window, and only if that combination had no billable result in the 24 hours before the window began. A new facet version counts separately.

### How can I optimize my Langfuse Cloud usage to reduce cost?

If your application scales and you want to optimize Langfuse Cloud cost, please check out [this guide](https://langfuse.com/faq/all/cutting-costs).

### Why does the Billable Units data source show no usage for older dates?

Billable units are counted from the time your deployment started recording them; earlier usage is not backfilled. Self-hosted deployments record them from v4.84.0 and need v4.90.0 or later for the data source, which is not available in the `legacy` [write mode](https://langfuse.com/faq/all/check-if-on-langfuse-v4).

[Ask another question](../ask-ai.md)
