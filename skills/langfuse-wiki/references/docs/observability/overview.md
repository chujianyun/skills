# AI Observability & Application Tracing

Generative AI systems are inherently non-deterministic. Therefore, debugging your application without any observability tool is more like guesswork. Implementing comprehensive AI observability gives you the tools to understand what's happening inside your application and why. It also gives your evaluations real production traces to run on, so you can continuously measure and improve your system.

The core of this is **application tracing** — structured logs of every request that capture the exact prompt sent, the model's response, token usage, latency, and any tools or retrieval steps in between.

Here's an example of a trace in the Langfuse UI:

  ![Example of a trace in the Langfuse UI showing nested observations, timing, inputs, outputs, and metadata across a multi-step agent workflow.](../../assets/images/docs/tracing-overview.png)

[**Watch this walkthrough**](https://langfuse.com/watch-demo) of Langfuse Observability and how to integrate it with your application.

## Getting Started

Start by [setting up your first trace](get-started.md), and compare it against our
[best practices guide](best-practices.md) so you're set up for success. If you're new to AI observability, take a look at the [core concepts](concepts.md) too.

<a id="sidebar-folder-docs-observability-features"></a>
## Use your traces

Once traces are coming in, the next step is to make sense of them and use what you learn to improve your agent. Read the chapter on [Monitoring in the Langfuse Academy](https://langfuse.com/academy/monitoring) to learn how to utilize your traces well.

For feature-specific implementation guidance, these are the most common ones to start with:

- Track [model usage and cost](features/token-and-cost-tracking.md)
- Monitor application quality with [scores](../evaluation/scores/overview.md)
- Discover recurring intents, outcomes, and issues with [Topics](features/topics.md)
- Analyze cost, latency, volume, and quality in [custom dashboards](../metrics/features/custom-dashboards.md)
- Get notified when a metric crosses a threshold with [alerts](features/alerts.md)

Browse the [Features section](#sidebar-folder-docs-observability-features) in the sidebar for a complete list of observability features.

## FAQ

### What is the difference between observability and tracing?

**Observability** is the broader capability of understanding the internal state of your system from its outputs. It encompasses tracing, metrics, and logging. **Tracing** is a specific observability technique that records the flow of a request through your system, preserving causal relationships between operations. In the context of LLM applications, tracing is the most important observability tool because it captures the full context of each request — prompts, responses, tool calls, and their relationships.

### What is application tracing?

Application tracing records the complete lifecycle of a request as it flows through your system. Each trace captures every operation — LLM calls, retrieval steps, tool executions, and custom logic — along with timing, inputs, outputs, and metadata. This gives you full visibility into what happened during each request, enabling debugging, performance optimization, and quality monitoring.

### How does Langfuse compare to other tracing solutions?

Langfuse is purpose-built for LLM applications, which means it natively understands LLM-specific concepts like token usage, model parameters, prompt/completion pairs, and evaluation scores. Unlike general-purpose APM tools, Langfuse provides features specific to AI engineering: [LLM-as-a-Judge evaluation](../evaluation/evaluation-methods/llm-as-a-judge.md), [prompt management](../prompt-and-skill-management/prompts/overview.md), [experiments and datasets](../evaluation/experiments/datasets.md), and [custom dashboards](../metrics/features/custom-dashboards.md). It's also [open source](https://langfuse.com/self-hosting) and can be self-hosted.

### Does Langfuse add latency to my application?

No. Langfuse SDKs send tracing data asynchronously in the background. Trace events are queued locally and flushed in batches, so your application's response time is not affected. See [queuing and batching](features/event-queuing-batching.md) for details.

[Ask another question](../ask-ai.md)
