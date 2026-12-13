# Core Concepts

This page digs into the underlying concepts of how Langfuse structures and captures your data. Understanding these will make debugging and working with traces easier.

Ready to start? Check out the [Get Started guide](get-started.md) to ingest your first trace.

<a id="observations-traces-and-sessions"></a>
## Observations, Traces, and Sessions

Langfuse organizes an application's data into three core concepts: observations, traces, and sessions.

<a id="observations-and-traces"></a>
### Observations & Traces

`Observations` are the individual steps of your application: LLM calls, tool calls, retrieval steps, and so on. They can be nested to reflect the structure of your application, and Langfuse supports several LLM-specific [observation types](features/observation-types.md) such as _generations_ and _events_. (Langfuse calls spans observations; `span` is also a specific observation type.)

A `trace` represents a single request or operation, for example one chatbot interaction from the user's question to the final response. It is the logical grouping of all observations that share the same `trace_id`.

Trace-level attributes such as `user_id`, `session_id`, `tags`, and `metadata` live on every observation within the trace; the SDKs propagate them automatically. Conceptually, Langfuse stores one observations table, and each row holds the observation-level data plus a copy of the trace-level attributes. This keeps queries and aggregations fast:

For day-to-day work in the observations table (filter recipes, saved views, the root-observations default), see [Working with the observations table](https://langfuse.com/faq/all/explore-observations-in-v4).

<a id="sessions"></a>
### Sessions

Optionally, traces can be grouped into [sessions](features/sessions.md).
Sessions are used to group traces that are part of the same user interaction.
A common example is a conversation in a chat interface.

Optionally, sessions aggregate traces

```mermaid
classDiagram
    Session "1" o-- "n" Trace
```

Example session in Langfuse UI

![Session view](../../assets/images/docs/session.png)

Using sessions is recommended for applications with multi-turn conversations or workflows. Please refer to the [Sessions](features/sessions.md) documentation to add sessions to your traces.

## Adding Attributes

Once you've structured your data into traces and observations, you can enrich them with additional attributes. These attributes act as labels that help you filter, segment, and analyze your traces for specific use cases.

There are different types of attributes you can add:

| Attribute                                                                   | Description                                                                                     |
| --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| [Environments](features/environments.md)                   | Separate data from different deployment contexts like `production`, `staging`, or `development` |
| [Tags](features/tags.md)                                   | Flexible labels to categorize traces by feature, API endpoint, or workflow                      |
| [User](features/user-tracking.md)                                  | Track which end-user triggered each trace                                                       |
| [Metadata](features/metadata.md)                           | Flexible key-value store for custom information                                                 |
| [Releases & Versions](features/releases-and-versioning.md) | Track application versions and component changes                                                |

<a id="how-langfuse-captures-data"></a>
## How Langfuse Captures Data

Now that you understand the data model, let's explore how Langfuse actually captures and processes your traces.

### Built on OpenTelemetry

Langfuse is built on [OpenTelemetry](https://opentelemetry.io/), an open standard for collecting telemetry data from applications.

This means you're not locked into using only Langfuse-specific SDKs. You can also send your traces to multiple destinations at once, like Langfuse for LLM observability and Datadog for infrastructure monitoring.

See the [OpenTelemetry integration guide](https://langfuse.com/integrations/native/opentelemetry) for detailed documentation on integrating OpenTelemetry with Langfuse.

#### Instrumentation

Instrumentation is the process of adding code to your application to record what it does. Once this recording is turned on, Langfuse (through OpenTelemetry) can automatically capture these events and structure them into traces and observations.

The [Get Started guide](get-started.md) walks you through the process of instrumenting a function in your application.

### Background Processing

In order to avoid slowing down your application, Langfuse doesn't send traces synchronously the moment they're created.
Instead, Langfuse batches traces locally and sends them in the background, keeping your application fast and responsive.

```mermaid
sequenceDiagram
    autonumber
    participant User as End user
    participant App as Application
    participant SDK as Langfuse SDK
    participant Exporter as Background exporter
    participant Langfuse as Langfuse backend

    loop Incoming requests over time
        User->>App: send request
        App->>SDK: createTrace() / log events
        SDK->>Exporter: enqueue(trace/events)
        Note over App,SDK: Tracing is non-blocking<br/>App continues handling request
        App-->>User: response
    end

    loop In the background
        Note over Exporter: Runs on a timer / batch size
        Exporter->>Langfuse: send(batched traces)
        Langfuse-->>Exporter: ack
    end
```

#### Long-running applications

The approach above works well for long-running applications (like web servers or APIs) because the background exporter continuously runs and has plenty of time to flush batches on its own.

#### Short-lived applications

For applications that start, execute something, and shut down quickly (short-lived applications), there's a risk that the application terminates while there are still unsent traces in the queue.

To avoid losing data, short-lived applications **must explicitly call [`flush()`](features/event-queuing-batching.md#manual-flushing) before exiting**. This forces the exporter to send all buffered traces immediately, so nothing is lost when the process terminates.

```mermaid
sequenceDiagram
    autonumber
    participant User as End user
    participant App as Application
    participant SDK as Langfuse SDK
    participant Exporter as Background exporter
    participant Langfuse as Langfuse backend

    User->>App: start script / job
    App->>SDK: createTrace()
    SDK->>Exporter: enqueue(trace)
    Note over Exporter: Trace buffered in memory

    alt No flush() used
        Note over Exporter: Exporter waits for next<br/>background send
        App-->>User: job finished
        App-->>App: process exits
        Note over App,Exporter: Process terminates before<br/>buffer is sent → traces lost
    else flush() used
        App->>SDK: flush() before exit
        SDK->>Exporter: flush()
        Exporter->>Langfuse: send(all buffered traces)
        Langfuse-->>Exporter: ack
        Note over Exporter: Buffer is now empty
        App-->>User: job finished
        App-->>App: process exits
    end
```
