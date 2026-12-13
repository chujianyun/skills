# Custom dashboards

Chart cost per trace, error rate, latency, and score pass rate for your application in [Dashboards](https://cloud.langfuse.com/project/~/dashboards). Ask [Halo](../../api-and-data-platform/features/halo.md#dashboards) or an agent connected through the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md#dashboards) to build the widgets and update them when your tracing changes. Combine filtered queries in one chart, calculate a formula, and add Markdown that explains what to watch.

  ![Widget editor showing queries for all observations and errors, and an A - B formula for successful observations, using synthetic data.](../../../assets/images/changelog/2026-12-09-dashboards-editor.png)

<a id="get-started"></a>
## Get started

You need dashboard edit permission (`dashboards:CUD`) to create and edit dashboards and widgets.

### Create or clone a dashboard

Select **New dashboard**, or edit any Langfuse-managed dashboard, including Home. Your first change to a managed dashboard creates a project-owned copy and leaves the original unchanged.

### Add charts and Markdown

Select **Add widget** to build a chart in the [widget editor](#widget-editor), ask Halo to [build it for you](#ai), or add Markdown for section headings and metric definitions.

<a id="widget-editor"></a>
## Build a widget in the editor

A widget plots up to five queries, labeled `A` to `E`, and up to five formulas that combine them. Filter a query in **Where** with the [filter search bar](../../observability/features/filter-search-bar.md) syntax, such as `level:ERROR` or `metadata.feature:checkout`. An environment filter there overrides the dashboard's environment selector for that query; the dashboard's date range and other filters still apply.

To chart an error rate, start from a query that counts all observations:

### Duplicate the query and filter it

Select **Duplicate query** and add `level:ERROR` to the copy's **Where**. Because `B` is `A` plus one filter, it counts the errors among exactly the observations that `A` counts.

_[Video: Duplicate a query and filter it to errors](https://static.langfuse.com/docs-videos/dashboards-formula-duplicate-query-2.mp4): In the widget editor, query A “All observations” counts observations over the past 7 days. “Duplicate query” creates query B, which is renamed “Errors” and filtered with level:ERROR in Where. The line chart then shows both counts._

### Add a formula

Select **Add formula** and enter `(B / A) * 100`. `B / A` alone gives a fraction such as `0.03`; multiplying by `100` shows it as `3`.

_[Video: Add an error rate formula](https://static.langfuse.com/docs-videos/dashboards-formula-add-2.mp4): “Add formula” opens a formula field that suggests the query letters. After typing (B / A) * 100 and naming the formula “Error rate”, the preview reports that the queries use different units: Count and Number._

### Hide the inputs

Hide `A` and `B` with their eye icons. The inputs are counts and the rate is a plain number, and a line chart can't plot different units together. Hidden queries still feed the formula. With only the rate visible, you can also select **Big number** to show it for the whole time range.

_[Video: Hide the formula inputs](https://static.langfuse.com/docs-videos/dashboards-formula-hide-inputs-2.mp4): The eye icons on queries A and B hide them from the chart, and the preview draws the daily error rate, which peaks on Dec 7. Selecting “Big number” then shows 2.95 for the past 7 days._

<a id="formulas"></a>
### How formulas calculate

Formulas support `+`, `-`, `*`, `/`, numbers, and parentheses, but not functions, histogram metrics, or other formulas. All inputs must use the same **Group by** field.

On a time-series chart, a formula runs separately for each point in time, using the query results for that point. On a daily chart, each day's cost per trace is that day's total cost divided by that day's number of traces. If an input has no data for a point, or the formula divides by zero, the line has a gap there instead of dropping to `0`.

Formulas only combine the values that queries return, so they can't compute a statistic across groups, such as the p90 of cost per session. Daily values also don't add up to a value for the whole range: summing daily unique users counts returning users more than once. Use **Big number** for whole-range values.

<a id="example-widgets"></a>
### Example widgets

These queries use **Observations** unless noted. Hide the queries a formula uses to plot only the result.

| Widget                                 | Queries                                                                                                                                                              | Formula |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| Cost per trace                         | `A`: `Sum` of **Total cost**. `B`: `Uniq` of **Trace id**.                                                                                                           | `A / B` |
| Cost per user or session               | `A`: `Sum` of **Total cost**. `B`: `Uniq` of **Unique user ids** or **Unique session ids**.                                                                          | `A / B` |
| Tokens per observation                 | `A`: `Sum` of **Total tokens**. `B`: **Count**.                                                                                                                      | `A / B` |
| Boolean score pass rate                | `A`: **Scores boolean**, `Avg` of **Value**.                                                                                                                         | None    |
| Numeric or categorical score pass rate | `A`: **Scores numeric** or **Scores categorical**, **Count** of passing scores, such as `value >= 0.8` or a pass label. `B`: **Count** of all scores with that name. | `A / B` |

<a id="breakdown-limits"></a>
### Breakdown limits

`metadata` keys can filter a query in **Where** but can't be used in **Group by**; see [Fields without a breakdown](#fields-without-a-breakdown).

High-cardinality fields (**User id**, **Session id**, **Experiment name**, **Experiment dataset id**, and score IDs) work in **Group by** on **Bar**, **Top list**, **Pie**, and **Table** charts, which show the top rows up to the **Row limit**. On **Line**, **Area**, and **Bars over time** charts, they work only when a filter on the same field narrows it to one value with `=` or at most `10` values with `any of`.

For how dashboard numbers and rules differ from Langfuse v3, see [Dashboard changes in Langfuse v4](https://langfuse.com/faq/all/dashboard-changes-in-v4).

<a id="fields-without-a-breakdown"></a>
### Fields without a breakdown

To compare values of a field that can't be used in **Group by**, such as a `metadata` key, add one filtered query per value and combine them with formulas. For example, to compare cost per observation for two features stored in metadata:

- Query `A` sums **Total cost** and Query `B` counts observations, both filtered with `metadata.feature:checkout`.
- Query `C` sums **Total cost** and Query `D` counts observations, both filtered with `metadata.feature:billing`.
- Hide `A` through `D` and plot two formulas: `A / B` for checkout cost per observation, and `C / D` for billing cost per observation.

Five queries per chart fit two values for a rate comparison like this; put more values on additional widgets. To add a series whenever a new value appears, ask [Halo](../../api-and-data-platform/features/halo.md#dashboards) or an agent on the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md#dashboards) to maintain the chart.

<a id="ai"></a>
## Build dashboards with Halo

Describe the dashboard you want to [Halo](../../api-and-data-platform/features/halo.md#dashboards), for example:

**Ask Halo**

```text
Build a dashboard for our support agent over the last seven days. Show request volume, total cost, cost per trace, error rate, and p95 latency.
```

<a id="home-dashboard"></a>
## Home and curated dashboards

Langfuse-managed dashboards (Home, Cost, Latency, Usage, and Agent) chart traffic, cost, token usage, latency, scores, tool calls, and [billable units](../../administration/billable-units.md#project-usage) without any setup. To change which dashboard everyone in the project sees on Home, select it in the dashboard selector on Home and choose **Set default**.

<a id="manage-widgets"></a>
## Manage and share widgets

A saved widget can appear on several dashboards, and editing it updates every placement. Duplicate it first when you want an independent variation.

Copy a widget from its menu and press **⌘/Ctrl+V** to paste it into any dashboard you can edit, including one in another project or Langfuse instance. To import a widget or dashboard JSON file exported from Langfuse, drop it onto a dashboard.

<a id="manage-dashboards-via-api"></a>
## Dashboard tools and APIs

Choose the interface that matches the work:

| Interface                                                                           | Use it for                                                                                  |
| ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [Halo](../../api-and-data-platform/features/halo.md#dashboards)                        | Creating and updating charts, formulas, Markdown, and layouts with in-app approval          |
| [MCP](../../api-and-data-platform/features/mcp-server.md#dashboards)                   | Agent-driven dashboard creation and maintenance with the current widget definition contract |
| [Dashboard REST API](https://api.reference.langfuse.com/#tag/unstabledashboards)    | Dashboard records and widget placements                                                     |
| [Widget REST API](https://api.reference.langfuse.com/#tag/unstabledashboardwidgets) | Reading widgets and creating or updating classic single-query widgets                       |
| [Metrics API](metrics-api.md)                                   | Querying aggregates for your own reporting; it does not save dashboards                     |

The [CLI](../../api-and-data-platform/features/cli.md) follows the REST API contracts. REST widget create and update requests do not accept the multi-query or Markdown `definition` field. Use the UI or MCP to author those widgets. REST reads include their definition.

**Saving a classic widget upgrades its format.** Editing and saving a classic widget in the UI, even just changing its name, gives it a saved definition. Subsequent classic REST updates return `409` instead of overwriting that definition. If an automation updates the widget through REST or the CLI, switch it to MCP before saving the widget in the editor.

The definition's `schemaVersion` identifies the complete widget format; `kind` distinguishes `multiQuery` and `markdown`. A widget's `revision` identifies its latest saved edit. MCP updates require the current `expectedRevision` and complete definition; fetch the widget again if an update conflicts.

Dashboard and widget REST endpoints under `/api/public/unstable` remain unstable. Multi-query widgets do not make these programmatic contracts stable. For executable examples and the current schema, call `getDashboardWidgetGuide` or consult the [MCP Reference](https://mcp.reference.langfuse.com).
