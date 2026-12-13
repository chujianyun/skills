# Data Deletion

There may be use-cases where you want to remove selected data from Langfuse, like erroneously created traces in a development flow, user data for PII, or your whole project.
In case you want to retain only recent data, you can use our [Data Retention](data-retention.md) feature.

You can delete unwanted data from Langfuse by:

- Deleting a single trace;
- Deleting a batch of traces;
- Deleting all traces in a session through the API;
- Deleting all traces that match a query filter;
- Deleting a project;
- Deleting an organization; or
- Deleting a user account.

Below, we will walk through each of the options and their guarantees.

## Deleting Traces

Note that all trace deletions will delete related entities like scores and observations across all data storages.

### Single Trace

**Langfuse UI**

To delete a single trace, open its detail view and hit the `Delete` button.
Confirm that you want to delete the given trace.

  ![Delete a single trace](../../assets/images/docs/delete-single-trace.png)

**API**

```
DELETE /api/public/traces/{traceId}​
```

See [reference](https://api.reference.langfuse.com/#tag/trace/DELETE/api/public/traces/%7BtraceId%7D).

### Batch of Traces

**Langfuse UI**

To delete a batch of traces, select them in the trace list and select `Delete` in the `Actions` dropdown.

  ![Delete a batch of traces](../../assets/images/docs/delete-trace-batch.png)

**API**

```
DELETE /api/public/traces
```

See [reference](https://api.reference.langfuse.com/#tag/trace/DELETE/api/public/traces).

<a id="delete-session-traces"></a>
### Delete a session's traces through the API

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Langfuse v4+ |

To delete a session's traces, retrieve their IDs and pass them to the existing batch deletion endpoint:

1. Starting with the current month, query [`GET /api/public/v2/observations`](https://api.reference.langfuse.com/#tag/observationsv2/GET/api/public/v2/observations) with `sessionId` and one-month time windows until a full calendar month contains no matching observations after following all continuation cursors. This read-only pass fixes the stopping boundary before any traces are deleted.
2. Query the complete resulting time range with `limit=100`, then follow `meta.cursor` until no cursor is returned.
3. Collect unique `traceId` values across pages. Use these trace IDs, not the observation IDs.
4. As soon as 1,000 unique trace IDs have accumulated, send them to [`DELETE /api/public/traces`](https://api.reference.langfuse.com/#tag/trace/DELETE/api/public/traces) with a JSON body of `{"traceIds": [...]}`, then continue reading. Delete any remaining IDs after the final page.

The Python example below uses `requests` (`pip install requests`). Set `LANGFUSE_BASE_URL` to your Langfuse region or self-hosted URL, and set `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` to the project ID and secret key. Replace the session ID with your value. The example scans backward from now, starting with the current partial month, then checking full calendar months. Each window includes its start and excludes its end, so boundaries do not overlap. **Assumption:** within the history accessible through the API, a full calendar month with no matching observations means there is no older session data to delete. The example stops there and does not check earlier months; use this workflow for recent sessions that fit within the API read window and do not resume after a month-long gap. An empty current partial month does not trigger the stop.

  On Langfuse Cloud, the Observations API v2 read window is 30 days on Hobby
  and 90 days on Core. This workflow can only discover traces returned within
  that window. Pro, Team, Enterprise, and self-hosted deployments do not apply
  this API read-window limit. A configured project-level retention policy can
  shorten the available history further.

The cursor tracks both the time frontier and IDs, so pagination can continue while deletion runs asynchronously. Keep the original `fromStartTime` and `toStartTime` fixed while paginating: manually setting the exclusive `toStartTime` to the last observation's timestamp could skip other observations with that same timestamp.

```python
import os
from datetime import datetime, timedelta, timezone

import requests

session_id = "your-session-id"
scan_end = datetime.now(timezone.utc)
base_url = os.environ["LANGFUSE_BASE_URL"].rstrip("/")


def previous_window(window_end):
    month_start = window_end.replace(
        day=1, hour=0, minute=0, second=0, microsecond=0,
    )
    if month_start == window_end:
        month_start = (month_start - timedelta(days=1)).replace(day=1)
        return month_start, window_end, True
    return month_start, window_end, False


def delete_batch(client, trace_ids):
    response = client.delete(
        f"{base_url}/api/public/traces",
        json={"traceIds": trace_ids},
        timeout=60,
    )
    response.raise_for_status()


def has_observations(client, window_start, window_end):
    params = {
        "sessionId": session_id,
        "fromStartTime": window_start.isoformat(),
        "toStartTime": window_end.isoformat(),
        "fields": "core",
        "limit": 1,
    }
    while True:
        response = client.get(
            f"{base_url}/api/public/v2/observations",
            params=params,
            timeout=60,
        )
        response.raise_for_status()
        page = response.json()
        if page["data"]:
            return True
        cursor = page["meta"].get("cursor")
        if not cursor:
            return False
        params["cursor"] = cursor


with requests.Session() as client:
    client.headers.update({
        "Authorization": f"Bearer {os.environ['LANGFUSE_SECRET_KEY']}",
        "langfuse-project-id": os.environ["LANGFUSE_PUBLIC_KEY"],
    })

    # Find the first originally empty full month before deleting anything.
    window_end = scan_end
    while True:
        window_start, current_window_end, full_month = previous_window(window_end)
        has_matches = has_observations(client, window_start, current_window_end)
        if not has_matches and full_month:
            scan_start = current_window_end
            break
        window_end = window_start

    seen_trace_ids = set()
    pending_trace_ids = []
    submitted = 0
    params = {
        "sessionId": session_id,
        "fromStartTime": scan_start.isoformat(),
        "toStartTime": scan_end.isoformat(),
        "fields": "core",
        "limit": 100,
    }

    while True:
        response = client.get(
            f"{base_url}/api/public/v2/observations",
            params=params,
            timeout=60,
        )
        response.raise_for_status()
        page = response.json()
        for observation in page["data"]:
            trace_id = observation["traceId"]
            if not trace_id or trace_id in seen_trace_ids:
                continue
            seen_trace_ids.add(trace_id)
            pending_trace_ids.append(trace_id)
            if len(pending_trace_ids) == 1000:
                delete_batch(client, pending_trace_ids)
                submitted += len(pending_trace_ids)
                pending_trace_ids = []

        cursor = page["meta"].get("cursor")
        if not cursor:
            break
        params["cursor"] = cursor

    if pending_trace_ids:
        delete_batch(client, pending_trace_ids)
        submitted += len(pending_trace_ids)

print(f"Submitted {submitted} traces for deletion.")
```

Deletion removes each selected trace and its related observations and scores, including observations outside the queried time range. It is asynchronous; see [deletion limitations](#trace-deletion-limitations) for timing and verification.

This workflow does not block future data for the same `sessionId`. Pause ingestion for the session and wait for in-flight data to become queryable before collecting IDs if you need to remove all of its current traces. Data that arrives after the read can require another pass.

### Delete by Query

**Langfuse UI**

To delete all traces that match a query filter, configure your desired filter in the traces list.
Select all items on the current page and change that to all items in the top bar.
Then select `Delete` in the `Actions` dropdown.

  ![Delete traces by query](../../assets/images/docs/delete-filtered-traces.png)

<a id="trace-deletion-limitations"></a>
### Limitations

  Trace deletion (e.g., deleting a user's traces by `userId` for a data deletion
  request) removes the traces and their related observations and scores. It does
  **not** remove personal data that may also be stored in other objects, such as datasets. To erase a user's data completely, delete those objects as
  well, or [delete the entire project](#deleting-a-project).

Most deletions in Langfuse happen instantly, but the deletion of tracing data does not.
Removing those records from our data warehouse is a resource intensive operation and, therefore, we rate limit
how many deletions we process at any point in time.
Usually, trace data is deleted from our system within 15 minutes of the delete call.
There is no deletion confirmation or notification; to verify that your data got deleted, query it again.

If you need to regularly clean up old data, consider using [Data Retention](data-retention.md) instead, which automatically deletes traces, observations, scores, and media assets older than a configured number of days.

## Deleting a Project

**Langfuse UI**

To delete a project, navigate to the project settings and scroll to the `Danger Zone` within the `General` section.
Confirm that you want to delete your project.
This action immediately revokes all API keys and schedules the project for deletion.
Project deletion is asynchronous, and the time it takes scales with the size of the
project.

  Deleting a project is irreversible and all data will be removed. Be cautious
  when executing this action. For very large projects, deletion can take multiple
  days. If deletion is slower than you expect, please reach out to
  [support](https://langfuse.com/support).

<a id="deleting-an-organization"></a>
## Deleting an Organization

**Langfuse UI**

Only organization owners can delete an organization, and only once every project in it has been deleted or transferred to another organization. Delete the projects first, then the organization.

Navigate to the organization settings and scroll to the `Danger Zone` within the `General` section.
Confirm that you want to delete your organization.
The organization and all associated user information will be removed from our system.

Two errors can block the deletion:

- `Please delete or transfer all projects before deleting the organization.` — at least one project still exists in the organization.
- `Deletion of your projects is still being processed, please try deleting the organization later` — you already deleted the remaining projects, but their data is still being purged in the background. Project deletion is asynchronous and takes longer for projects with more data; wait and retry. The error is not a permissions problem.

<a id="deleting-a-user-account"></a>
## Deleting a User Account

Users can delete their own account from the Account Settings page on both Langfuse Cloud and self-hosted Langfuse (v3.117.0 and later). Navigate to Account Settings from the user menu, then select **Delete Account** in the Danger Zone and confirm with your email address.

If you are the sole owner of an organization, you must first add another owner or [delete the organization](#deleting-an-organization) before you can delete your account.

  ![Delete user account](../../assets/images/docs/delete-account-settings.png)

Deleting an account removes the user record together with the user's organization and project memberships, sessions, and linked sign-in methods. References to the user on shared resources (for example, "created by" on prompts, API keys, or evaluators) are set to empty. Organizations, projects, and the data in them (traces, observations, scores, datasets, prompts) are not deleted; delete these separately if needed.

**Self-hosted Langfuse:** If you run a version older than v3.117.0 or need to remove a user who can no longer sign in, delete the user from the `users` table in Postgres (`DELETE FROM users WHERE email = '<email>';`). Related records are removed or unlinked by the database's foreign key constraints. This bypasses the last-owner check, so make sure every organization the user owns has another owner first.
