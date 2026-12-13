# Data Retention

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Enterprise Edition |

With Langfuse's Data Retention feature, you can control how long your event data (Traces, Observations, Scores, and Media Assets) is stored in Langfuse.

The same project retention policy also applies to [Halo](../api-and-data-platform/features/halo.md) conversations, based on when each conversation was last updated.

**Project data retention does not delete audit logs or dataset items.** If you add a trace to a dataset, the saved dataset item remains usable after the original trace expires. Adding a trace to a dataset does not protect the trace from deletion.

## Configuration

Data retention is configured on a project level, and we accept a number of days with a minimum of 3 days.
Project owners and administrators can change the setting in **Project Settings → Data Retention**.

  Without a retention policy, Langfuse does not automatically delete event data
  (Traces, Observations, Scores, and Media Assets). On self-hosted instances,
  data is stored indefinitely by default. On Langfuse Cloud, each plan includes
  a data access window (Hobby: 30 days, Core: 90 days, Pro and Enterprise: 3
  years). The data access window limits how much history you can view, but
  does not delete data. See [data access vs. data
  retention](https://langfuse.com/faq/all/data-access-vs-data-retention) for details.

_[Video: Set data retention](https://static.langfuse.com/docs-videos/data-retention.mp4): Project Settings > General > Data Retention. Enter 30 and click “Save”; the project now keeps data for 30 days._

Data retention can also be configured via the [Organization Management API](scim-and-org-api.md).

Retention is a per-project setting. There is no organization- or team-level retention policy: to apply the same window across many projects, set it on each project, in the UI or via the Organization Management API. On self-hosted instances, `LANGFUSE_INIT_PROJECT_RETENTION` sets the retention of the project created at startup.

## Details

Langfuse deletes traces, observations, scores, and media assets that are older than the configured retention period. Media associated with saved dataset items is excluded (see [Dataset media](#dataset-media)).

On Langfuse Cloud, background jobs check for expired traces, observations, and scores throughout the day, roughly once an hour. Media cleanup runs separately. On self-hosted instances, retention cleanup runs once a day by default. A trace under a 30-day policy is eligible for deletion as soon as its timestamp is more than 30 days old. The exact time of deletion varies.

We use the following properties per entity to decide whether they are outside the retention window:

- **Traces**: `timestamp`
- **Observations**: `start_time`
- **Scores**: `timestamp`
- **Media Assets**: `created_at`

Deleted assets cannot be recovered. If you need to preserve data beyond the retention window, you can set up a [Blob Storage Export](../api-and-data-platform/features/export-to-blob-storage.md) to automatically sync traces, observations, and scores to S3, GCS, or Azure on a recurring schedule.

<a id="retention-scope"></a>
## What does project retention delete?

| Data                               | Effect of project retention                                                                                             |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Traces, observations, and scores   | Deleted when they fall outside the retention window, including those linked to datasets or experiments.                 |
| Halo conversations                 | Deleted based on their last update, together with their runs and events. See [Halo conversations](#halo-conversations). |
| Audit logs                         | Unaffected by project retention.                                                                                        |
| Datasets and dataset items         | Unaffected. Saved input, expected output, and metadata remain available.                                                |
| Dataset runs and dataset run items | The records remain, but their linked experiment traces, observations, and scores can expire.                            |
| Media assets stored in Langfuse    | Deleted when they expire, unless associated with saved dataset items.                                                   |

<a id="halo-conversations"></a>
### Halo conversations

Halo conversations expire when their last update (`updated_at`) falls outside the project's retention window. Without a project retention policy, conversations are not automatically deleted by retention.

Conversation cleanup runs separately from event data cleanup. Deletion is asynchronous: conversations with unfinished runs are retained until those runs finish or are reconciled, and run-specific MCP API keys must be revoked before deletion. Deleting a conversation also deletes its runs and events and cannot be undone.

Disabling Halo does not pause conversation retention. For worker controls and licensing requirements, see [self-hosted Halo retention](https://langfuse.com/self-hosting/configuration/halo#conversation-retention).

<a id="dataset-items-and-source-traces"></a>
### If I add a trace to a dataset, will the dataset item be deleted?

**No.** When you add a trace or observation to a [dataset](../evaluation/experiments/datasets.md) from the trace view, Langfuse saves the selected input, expected output, and metadata as a separate dataset item. It also stores a reference to the source trace or observation.

For example, with **30-day retention**, after the source trace falls outside the retention window and cleanup deletes it:

- The dataset item and its saved data remain available for future experiments.
- The source link points to a deleted trace. You can no longer inspect the original trace's [observations](../observability/concepts.md#observations-traces-and-sessions), timing, or other details through that link.

Adding an older trace to a dataset does not reset the trace's retention window.

<a id="experiment-results"></a>
### What happens to experiment results?

Traces, observations, and scores created by experiments follow the project's retention policy too. Dataset run and run-item records do not preserve this linked data: once it expires, the corresponding trace details and scores are no longer available, even though the experiment records remain.

<a id="dataset-media"></a>
### Dataset media

Langfuse-managed media associated with saved dataset items is excluded from retention deletion, including when the original trace expires. See [multi-modal dataset items](../evaluation/experiments/datasets.md#multi-modal-dataset-items) for how to save media with a dataset item.

External URLs are references to files hosted elsewhere. Saving an external URL in a dataset item does not copy the file into Langfuse or ensure that it remains available; its availability depends on the external host.

## Self-hosted Instances

To use the Data Retention feature in a self-hosted environment, you need to grant `s3:DeleteObject` to the Langfuse IAM role on all buckets (see [Blob Storage (S3) docs](https://langfuse.com/self-hosting/deployment/infrastructure/blobstorage)).
Note that Langfuse only issues delete statements on the API.
If you use versioned buckets, delete markers and non-current versions need to be removed manually or with a lifecycle rule.
