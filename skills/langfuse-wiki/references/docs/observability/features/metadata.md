# Metadata

Observations (see [Langfuse Data Model](../concepts.md)) can be enriched with metadata to help you better understand your application and to correlate observations in Langfuse.

You can filter by metadata keys in the Langfuse UI and API.

<a id="choosing-between-tags-and-metadata"></a>
## Choosing between tags and metadata

For new instrumentation, prefer **metadata for structured attributes**. Use **tags for a small, stable set of independent labels**. Both can help you filter observations, but their structure and aggregation behavior differ.

|                      | Metadata                                                                          | Tags                                                                 |
| -------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Structure            | Named key-value pairs                                                             | A set of string labels                                               |
| Example              | `{"workflow": "checkout", "customer_id": "123"}`                                  | `["billing", "priority"]`                                            |
| Choose it for        | Attributes with a clear name and value, including identifiers and request context | Membership in several categories                                     |
| Design consideration | A field can have many distinct values, making some aggregations expensive         | Labels can overlap, making breakdowns and totals harder to interpret |

Use dedicated fields such as [environment](environments.md), [user ID](user-tracking.md), and [session ID](sessions.md) when they match the information you are recording.

### Filtering and grouping are different

Filtering answers "show observations for customer 123." Grouping answers "show costs for every customer." A field can be useful for filtering without being available or efficient as a dashboard grouping dimension.

Before choosing a field specifically for reporting, check the supported dimensions in [Custom dashboards](../../metrics/features/custom-dashboards.md) and the [Metrics API](../../metrics/features/metrics-api.md). Metadata filtering does not imply support for arbitrary metadata breakdowns.

### Plan for distinct values and overlapping categories

Cardinality is the number of distinct values. A workflow field might have ten values; a customer ID might have millions. Prefer metadata for such identifiers rather than creating a tag for each value. Metadata preserves their structure, but does not remove the cost of aggregating many distinct values.

Tags introduce another consideration: one observation can belong to several categories. Grouping by individual labels and grouping by complete tag combinations answer different questions. Check the breakdown behavior before interpreting or adding together category totals.

## Metadata values

With Python SDK v5 and JS/TS SDK v6 on Langfuse v4.59.0 and later, nested objects become filterable dotted paths, such as `a.b`. If two keys map to the same dotted path, the first value wins. Metadata values are stored as strings. Numeric comparisons (`=`, `>`, `<`, `>=`, `<=`) work on values that parse as numbers, in the UI and in the [Observations API](../../api-and-data-platform/features/public-api.md#observations-filters). Booleans are filtered as text.

## Propagated Metadata

Use `propagate_attributes()` to ensure metadata is automatically applied to all observations within a context. Propagated metadata are key-value pairs. In Python SDK v5 and JS/TS SDK v6, values can be strings, numbers, booleans, lists, or objects. Each value must be 200 characters or fewer as JSON, so a string can have at most 198 characters; longer values are dropped with a warning. Top-level `null` / `None` values are dropped with a warning too. In Python SDK v4 and JS/TS SDK v5, use string values of 200 characters or fewer. Use alphanumeric characters for keys.

**Python SDK**

When using the `@observe()` decorator:

```python /propagate_attributes/
from langfuse import observe, propagate_attributes

@observe()
def process_data():
    # Propagate metadata to all child observations
    with propagate_attributes(
        metadata={"source": "api", "region": "us-east-1", "user_tier": "premium"}
    ):
        # All nested observations automatically inherit this metadata
        result = perform_processing()
        return result
```

When creating observations directly:

```python /propagate_attributes(metadata={"request_id": "req_12345", "region": "us-east-1"})/
from langfuse import get_client, propagate_attributes

langfuse = get_client()

with langfuse.start_as_current_observation(as_type="span", name="process-request") as root_span:
    # Propagate metadata to all child observations
    with propagate_attributes(metadata={"request_id": "req_12345", "region": "us-east-1"}):
        # All observations created here automatically have this metadata
        with root_span.start_as_current_observation(
            as_type="generation",
            name="generate-response",
            model="gpt-4o"
        ) as gen:
            # This generation automatically has the metadata
            pass
```

**JS/TS SDK**

When using the context manager:

```ts /propagateAttributes/
import { startActiveObservation, propagateAttributes } from "@langfuse/tracing";

await startActiveObservation("context-manager", async (span) => {
  span.update({
    input: { query: "What is the capital of France?" },
  });

  // Propagate metadata to all child observations
  await propagateAttributes(
    {
      metadata: { source: "api", region: "us-east-1", userTier: "premium" },
    },
    async () => {
      // All observations created here automatically have this metadata
      // ... your logic ...
    }
  );
});
```

When using the `observe` wrapper:

```ts /propagateAttributes/
import { observe, propagateAttributes } from "@langfuse/tracing";

const processData = observe(
  async (data: string) => {
    // Propagate metadata to all child observations
    return await propagateAttributes(
      { metadata: { source: "api", region: "us-east-1" } },
      async () => {
        // All nested observations automatically inherit this metadata
        const result = await performProcessing(data);
        return result;
      }
    );
  },
  { name: "process-data" }
);

const result = await processData("input");
```

See [JS/TS SDK docs](../sdks/overview.md) for more details.

**OpenAI (Python)**

```python /propagate_attributes/
from langfuse import get_client, propagate_attributes
from langfuse.openai import openai

langfuse = get_client()

with langfuse.start_as_current_observation(as_type="span", name="openai-call"):
    # Propagate metadata to all observations including OpenAI generation
    with propagate_attributes(
        metadata={"source": "api", "region": "us-east-1"}
    ):
        completion = openai.chat.completions.create(
            name="test-chat",
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a calculator."},
                {"role": "user", "content": "1 + 1 = "}
            ],
            temperature=0,
        )
```

**OpenAI (JS/TS)**

```ts /propagateAttributes/
import OpenAI from "openai";
import { observeOpenAI } from "@langfuse/openai";
import { startActiveObservation, propagateAttributes } from "@langfuse/tracing";

await startActiveObservation("openai-call", async () => {
  // Propagate metadata to all observations
  await propagateAttributes(
    {
      metadata: { source: "api", region: "us-east-1" },
    },
    async () => {
      const res = await observeOpenAI(new OpenAI()).chat.completions.create({
        messages: [{ role: "system", content: "Tell me a story about a dog." }],
        model: "gpt-3.5-turbo",
        max_tokens: 300,
      });
    }
  );
});
```

**Langchain (Python)**

```python /propagate_attributes/
from langfuse import get_client, propagate_attributes
from langfuse.langchain import CallbackHandler

langfuse = get_client()
langfuse_handler = CallbackHandler()

with langfuse.start_as_current_observation(as_type="span", name="langchain-call"):
    # Propagate metadata to all child observations
    with propagate_attributes(
        metadata={"foo": "bar", "baz": "qux"}
    ):
        response = chain.invoke(
            {"topic": "cats"},
            config={"callbacks": [langfuse_handler]}
        )
```

**Langchain (JS/TS)**

```ts /propagateAttributes/
import { startActiveObservation, propagateAttributes } from "@langfuse/tracing";
import { CallbackHandler } from "@langfuse/langchain";

const langfuseHandler = new CallbackHandler();

// Propagate metadata to all child observations
await propagateAttributes(
  {
    metadata: { key: "value" },
  },
  async () => {
    await chain.invoke(
      { input: "<user_input>" },
      { callbacks: [langfuseHandler] }
    );
  }
);
```

**Flowise**

You can set the `metadata` via the override configs, see the [Flowise Integration docs](https://langfuse.com/integrations/no-code/flowise) for more details.

## Non-Propagated Metadata

You can also add metadata to specific observations only:

**Python SDK**

```python
# Python SDK
from langfuse import get_client

langfuse = get_client()

with langfuse.start_as_current_observation(as_type="span", name="process-request") as root_span:
    # Add metadata to this specific observation only
    root_span.update(metadata={"stage": "parsing"})

    # ... or access span via the current context
    langfuse.update_current_span(metadata={"stage": "parsing"})
```

**JS/TS SDK**

```typescript
// TypeScript SDK
import {
  startActiveObservation,
  updateActiveObservation,
} from "@langfuse/tracing";

await startActiveObservation("process-request", async (span) => {
  // Add metadata to this specific observation only
  span.update({
    metadata: { stage: "parsing" },
  })

  // ... or access span via the current context
  updateActiveObservation({
    metadata: { stage: "parsing" },
  });
});
```
