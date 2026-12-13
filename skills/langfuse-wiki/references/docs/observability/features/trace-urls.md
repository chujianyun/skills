# Trace URLs

Each trace has a unique URL that you can use to share it with others or to access it directly.

## Get trace url

Sometimes, it is useful to get the trace URL directly in the SDK. E.g. to add it to your logs or interactively look at it when running experiments in notebooks.

**Python SDK**

When using the `@observe()` decorator:

```python
from langfuse import observe, get_client

@observe()
def process_data():
    langfuse = get_client()

    # Get the URL of the current trace
    trace_url = langfuse.get_trace_url()
    print(f"View trace at: {trace_url}")

    # or pass the trace id
    trace_id = langfuse.get_current_trace_id()
    trace_url = langfuse.get_trace_url(trace_id=trace_id)
```

When using context managers:

```python
from langfuse import get_client

langfuse = get_client()

with langfuse.start_as_current_observation(as_type="span", name="process-request") as span:
    # Get the URL of this trace
    trace_url = langfuse.get_trace_url()
    print(f"View trace at: {trace_url}")

    # or pass the trace id
    trace_id = langfuse.get_current_trace_id()
    trace_url = langfuse.get_trace_url(trace_id=trace_id)
```

**JS/TS SDK**

```ts
import { LangfuseClient } from "@langfuse/client";
import { startObservation } from "@langfuse/tracing";

const langfuse = new LangfuseClient();

const rootSpan = startObservation("my-trace");
const traceUrl = await langfuse.getTraceUrl(rootSpan.traceId);

console.log("Trace URL: ", traceUrl);
```

**Langchain (JS/TS)**

Use the interoperability of the Langfuse SDK with the Langchain integration to get the URL of a trace ([interop docs](https://langfuse.com/integrations/frameworks/langchain#interoperability)).

```ts
import { CallbackHandler } from "@langfuse/langchain";
import { startActiveObservation } from "@langfuse/tracing";
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();
const langfuseHandler = new CallbackHandler();

await startActiveObservation("langchain-call", async (span) => {
  await chain.invoke(
    { input: "<user_input>" },
    { callbacks: [langfuseHandler] },
  );

  // Get the trace URL
  const traceUrl = await langfuse.getTraceUrl(span.traceId);
  console.log("Trace URL: ", traceUrl);
});
```

## Share trace via url

By default, only members of your Langfuse project can view a trace.

You can make a trace `public` to share it via a public link. This allows others to view the trace without needing to log in or be members of your Langfuse project.

_Example: https://cloud.langfuse.com/project/clkpwwm0m000gmm094odg11gi/traces/2d6b96f2-0a4d-4366-99a5-1ad558c66e99_

**Langfuse UI**

_[Video: Share a trace publicly](https://static.langfuse.com/docs-videos/share-trace.mp4): Trace detail. Open the “⋯” (More actions) menu in the trace header and click “Make Public”; a toast confirms “Trace shared publicly” and that the link was copied. Reopening the menu now offers “Copy share link” and “Unshare”._

**Python SDK**

When using the `@observe()` decorator:

```python
from langfuse import observe, get_client

@observe()
def process_data():
    langfuse = get_client()

    # Make the current trace public
    langfuse.set_current_trace_as_public()
```

When using context managers:

```python
from langfuse import get_client

langfuse = get_client()

with langfuse.start_as_current_observation(as_type="span", name="process-request") as span:
    # Make this trace public
    span.set_trace_as_public()

    # Get the URL to share
    trace_id = langfuse.get_current_trace_id()
    trace_url = langfuse.get_trace_url(trace_id=trace_id)
    print(f"Share this trace at: {trace_url}")
```

**JS/TS SDK**

```ts /setTraceAsPublic/
import { startObservation } from "@langfuse/tracing";

const rootSpan = startObservation("my-trace");

rootSpan.setTraceAsPublic();

rootSpan.end();
```

<a id="disable-public-sharing"></a>
### Disable public sharing

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Enterprise Edition |

Organization owners and admins can turn off **Public sharing** in **Organization settings** → **General**. While it is off, traces and sessions cannot be made public, and existing share links show the same error as a private trace.

Langfuse keeps track of which traces and sessions were shared. When you turn public sharing back on, their links work again, including traces that an SDK marked as public while sharing was off. To keep one private, open it and click **Unshare** before you turn sharing back on.

Self-hosted instances can turn off public sharing for every organization with [`LANGFUSE_DISABLE_PUBLIC_SHARING`](https://langfuse.com/self-hosting/administration/ui-customization#public-sharing).
