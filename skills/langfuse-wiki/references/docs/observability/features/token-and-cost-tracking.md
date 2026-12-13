# Model Usage & Cost Tracking

Langfuse tracks the usage and cost of every LLM call in your application, so you can monitor spend across models, use cases, and over time.

  ![Cost tracking dashboard in Langfuse showing cost by model, cost over time,
  and top users and use cases by
  cost](https://langfuse.com/images/docs/cost-tracking-dashboard.png)

For most users, cost tracking works out of the box. Langfuse ships with prices for popular models from OpenAI, Anthropic, and Google, and most [integrations](https://langfuse.com/integrations) capture usage and cost automatically, so in most cases you don't need to configure anything.

<a id="use-cost-data"></a>
## What you can do with cost data

Once usage and cost are tracked, you can put the data to work:

- **[Create dashboards](../../metrics/features/custom-dashboards.md):** monitor cost across models, tags, or users.
- **[Set up alerts](alerts.md):** get notified automatically when spend crosses a threshold.
- **[Query with the Metrics API](../../metrics/features/metrics-api.md):** retrieve aggregated usage and cost, filtered by application type, user, or tags, for analytics, billing, and rate-limiting.

<a id="how-it-works"></a>
## How cost tracking works

For every LLM generation, Langfuse records two things, each broken down by **usage type** (for example `input` and `output`, or more specific types like `cached_tokens` and `audio_tokens` that vary by provider):

- **Usage details**: number of units consumed per usage type
- **Cost details**: USD cost per usage type

  ![Model cost breakdown in Langfuse
  UI](https://langfuse.com/images/docs/costs-and-usage-example.png)

Both are captured on observations of [type](observation-types.md) `generation` and `embedding`. Usage must be ingested, while cost can be either:

- [**Ingested**](#ingest): you send the usage and cost from the LLM response, via the API, SDKs, or an integration.
- [**Inferred**](#infer): Langfuse calculates cost from submitted usage and the generation's `model` parameter, using a model definition that stores prices per usage type. Langfuse ships with definitions for popular OpenAI, Anthropic, and Google models, and you can [add your own](#custom-model-definitions).

When both are available, **ingested costs take priority** over inferred ones:

```mermaid
flowchart LR
  A[Ingested Observation]
  B["Usage (tokens or other unit)"]
  C["Cost (in USD)"]
  A --> D{Includes usage?}
  D -->|Yes| B
  D -->|No| E[Usage unavailable]
  A --> F{Includes cost?}
  F -->|Yes| C
  F -->|No| G{Usage and model prices available?}
  G -->|Yes| H(Multiply usage by price) --> C
  G -->|No| I[Cost unavailable]
  B --> G
```

<a id="infer"></a>
## Model definitions and prices

When cost is not ingested directly, Langfuse infers it. The `model` parameter of the generation is matched to a **model definition**, which stores a price per usage type. Langfuse then multiplies those prices by the observation's usage to calculate cost. This is especially useful for model providers or self-hosted models that do not include cost in the response.

Langfuse comes with a **list of predefined popular models** including **OpenAI, Anthropic, Google**. Check out the [full list](https://cloud.langfuse.com/project/~/models) (you need to sign in).

You can manage prices in **Project Settings > Models**, add [custom model definitions](#custom-model-definitions) per project or [organization-wide](#organization-model-definitions), or request official support for new models via [GitHub](https://langfuse.com/issue).

  ![Model Definitions table in Langfuse Project Settings, showing match
  patterns and prices per unit](https://langfuse.com/images/docs/model-definitions-settings.jpg)

<a id="default-price-updates"></a>
### When default prices update

Default prices ship with each Langfuse release. A [daily audit](https://github.com/langfuse/langfuse/actions/workflows/model-price-audit.yml) checks official provider documentation and opens a pull request when a price, pricing tier, or new major model should change. See [how that audit works](#default-model-price-maintenance).

- **Langfuse Cloud** receives the updated default prices with every release.
- **Self-hosted** deployments use the default prices shipped with the version they run. Those prices update when you [upgrade](https://langfuse.com/self-hosting/upgrade) to a release that includes them. To price a model your version does not include, or to use your own rates, add a [custom model definition](#custom-model-definitions) or [ingest the cost directly](#ingest).

Updated prices apply to generations ingested after the update. Generations already stored keep the cost calculated at ingestion time.

### Usage

Usage must be submitted by your integration or [ingested manually](#ingest).

Langfuse no longer estimates token counts from inputs and outputs. If neither usage nor cost is submitted, no cost is calculated. See the [tokenization retirement announcement](https://langfuse.com/changelog/2026-11-06-retiring-tokenization) for the rationale and next steps.

### Cost

Model definitions include prices per usage type. Usage types must match exactly with the keys in the `usage_details` object of the generation.

Langfuse automatically calculates cost for ingested generations at the time of ingestion if (1) usage is ingested, (2) and a matching model definition includes prices.

<a id="custom-model-definitions"></a>
### Adding custom model definitions

You can flexibly add your own model definitions (incl. [pricing tiers](#pricing-tiers)) to Langfuse. This is especially useful for self-hosted or fine-tuned models which are not included in the list of Langfuse maintained models.

**Langfuse UI**

To add a custom model definition in the Langfuse UI, you can either click on the "+" sign next to the model name or navigate to the **Project Settings > Models** to add a new model definition.

Then you can add the prices per token type and save the model definition. Now all **new traces** with this model and submitted usage will have cost inferred.

_[Video: Add a custom model price from a generation](https://static.langfuse.com/docs-videos/2025-10-20-custom-model-definition-169.mp4): Trace detail with a generation on model grok-4-fast that shows “no cost”. Click the model badge in the generation header to open the “Create Model” dialog, prefilled with the model name, match pattern and usage types. Enter prices per unit for input and output, review the price preview and click “Submit”. Langfuse opens the new model under Project Settings > Models._

**API**

Model definitions can also be managed programmatically via the [Models API](https://api.reference.langfuse.com/#tag/models):

```bash
GET    /api/public/models
POST   /api/public/models
GET    /api/public/models/{id}
PUT    /api/public/models/{id}
DELETE /api/public/models/{id}
```

Each model includes a `scope` (`PROJECT`, `ORGANIZATION`, or `LANGFUSE`); only `PROJECT` models can be modified here. To manage organization models programmatically, use the [Organization Models API](https://api.reference.langfuse.com/#tag/organizationmodels).

<a id="organization-model-definitions"></a>
### Organization model definitions

Define models once for every project in **Organization Settings > Models**, or manage them via the [Organization Models API](https://api.reference.langfuse.com/#tag/organizationmodels) with an [organization-scoped API key](../../administration/scim-and-org-api.md). Every project inherits them unless it defines a matching project model (see [model resolution](#model-resolution)).

- **Cloning and overrides:** Use **Clone to organization** on a Langfuse default to start from its prices, or **Clone to project** in **Project Settings > Models** to override an organization model for one project. Existing project models with matching patterns continue to win until deleted.
- **Overridden label vs. ingestion:** The **Overridden** label compares model names only, while ingestion matches regex patterns.
- **Test Model Match:** On the organization page, it tests against organization models and Langfuse defaults only; project models can still win inside a project.
- **Permissions and auditing:** Managed by organization Owners and Admins ([RBAC](../../administration/access-control-rbac.md#reading-scopes)), with changes recorded in the [audit log](../../administration/audit-logs.md).

<a id="model-resolution"></a>
### Model resolution

When cost is not [ingested directly](#ingest), Langfuse matches the generation's `model` value against each definition's **match pattern** (Postgres regex).

```mermaid
flowchart TD
  A["Generation: model name and usage"] --> P{"Matches a project<br/>model's pattern?"}
  P -->|Yes| PM[Project model]
  P -->|No| O{"Matches an organization<br/>model's pattern?"}
  O -->|Yes| OM[Organization model]
  O -->|No| L{"Matches a Langfuse<br/>model's pattern?"}
  L -->|Yes| LM[Langfuse model]
  L -->|No| N[No inferred cost]
  PM --> T["Select the pricing tier"]
  OM --> T
  LM --> T
  T --> C["Cost = usage x tier price,<br/>per usage type"]
```

- **Level beats specificity:** Project > Organization > Langfuse. A broad project pattern like `(?i)^gpt-4o` also captures `gpt-4o-mini`, even if a Langfuse default matches it exactly.
- **Same-level ties:** The latest start date wins (undated models come last), then the most recently updated model. The start date is a sort key only; it is not compared against the generation timestamp.
- **No cross-definition fallback:** Langfuse picks one [pricing tier](#how-tier-matching-works) from the winning model only. Usage types missing from that tier stay unpriced, even if a lower level defines them.

**Example:** An organization defines `gpt-4o` (`(?i)^(openai/)?(gpt-4o)$`), and Project B defines a project model with `(?i)^gpt-4o`.

| Ingested `model` | Project A (no project models) | Project B                  |
| ---------------- | ----------------------------- | -------------------------- |
| `gpt-4o`         | Organization `gpt-4o`         | Project model              |
| `gpt-4o-mini`    | Langfuse `gpt-4o-mini`        | Project model              |
| `my-local-llm`   | No match, no inferred cost    | No match, no inferred cost |

<a id="pricing-tiers"></a>
### Pricing Tiers

Some model providers charge different rates depending on context length or request attributes. For example, Anthropic's Claude Sonnet 4.5 and Google's Gemini 2.5 Pro apply higher pricing when more than 200K input tokens are used, while [OpenAI Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) charges a premium based on the request's `service_tier`.

Langfuse supports **pricing tiers** for models, enabling accurate cost calculation across usage thresholds, model parameters, and metadata.

<a id="how-tier-matching-works"></a>
#### How tier matching works

Each model can have multiple pricing tiers, each with:

| Field          | Description                                            |
| -------------- | ------------------------------------------------------ |
| **Name**       | A descriptive name (e.g., "Standard", "Large Context") |
| **Priority**   | Evaluation order (0 is reserved for default tier)      |
| **Conditions** | Rules that determine when the tier applies             |
| **Prices**     | Cost per usage type for this tier                      |

When calculating cost, Langfuse evaluates tiers in priority order (excluding the default tier). The first tier whose conditions are satisfied is used. If no conditional tier matches, the default tier is applied.

Each condition selects one of these sources:

| Source               | How it matches                                                                                                                                                                                |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Usage details**    | Match usage-detail keys with a regex, sum their values, and compare the result with `gt`, `gte`, `lt`, `lte`, `eq`, or `neq`. You can also control whether the key pattern is case-sensitive. |
| **Model parameters** | Match a top-level model-parameter key against one or more exact values.                                                                                                                       |
| **Metadata**         | Match a top-level metadata key against one or more exact values.                                                                                                                              |

For model parameters and metadata, select the source in the pricing-tier editor, enter the **Top-level key**, and add comma-separated exact values. String, number, and boolean values are compared as strings. Nested paths and non-primitive values are not supported. When a tier has multiple conditions, all of them must match.

Examples:

**Claude Sonnet Large context tier**

The "Large Context" tier for Claude Sonnet 4.5 has a condition: `input > 200000`, meaning it applies when the sum of all usage details matching the pattern "input" exceeds 200,000 tokens.

**OpenAI Fast mode**

OpenAI Fast mode tiers match the top-level model parameter `service_tier` against `fast` or `priority`. For GPT-5.6 models, this condition is combined with the input-token threshold to distinguish Standard/Fast and short/long-context prices.

<a id="faq"></a>
### Frequently asked questions

<a id="default-model-price-maintenance"></a>
#### How does Langfuse keep default model prices up to date?

Langfuse maintains its [default model definitions](https://github.com/langfuse/langfuse/blob/main/worker/src/constants/default-model-prices.json) in the open-source repository. A [daily automated audit](https://github.com/langfuse/langfuse/actions/workflows/model-price-audit.yml) checks official provider sources for changed prices, pricing tiers, usage-key mappings, and newly released major models.

The audit follows an evidence-first workflow:

1. It verifies model IDs, prices, units, usage keys, and pricing tiers against official provider documentation.
2. It makes focused changes only when the provider evidence can be represented safely in Langfuse. Uncertain findings are reported without changing the defaults.
3. It validates the pricing data and any changed model-matching patterns.
4. When changes are needed, a pull request is opened.

This process keeps the default definitions current without relying on a third-party pricing aggregator. Approved changes ship in the next Langfuse release. See [When default prices update](#default-price-updates) for how Langfuse Cloud and self-hosted deployments pick them up.

<a id="cost-inference-for-reasoning-models"></a>
#### Why doesn't Langfuse estimate token usage from inputs and outputs?

Text-based token estimates can produce incorrect costs for thinking models and cached-token pricing.

Langfuse no longer estimates token usage for any model. Cost tracking requires submitted usage or costs. Use an [integration](https://langfuse.com/integrations) that captures provider usage, or [ingest usage or costs manually](#ingest).

[Ask another question](../../ask-ai.md)

<span id="ingest-usage-and-cost-manually" />

<a id="ingest"></a>
## Ingest usage and cost manually

While Langfuse tracks this data automatically (if it unexpectedly doesn't, open an [issue](https://langfuse.com/issue) on GitHub), you might want to ingest it yourself in some cases, for example custom or self-hosted models Langfuse cannot price, private pricing, or exact provider counts you want recorded verbatim.

**Python SDK**

```python
from langfuse import get_client
import anthropic

langfuse = get_client()
anthropic_client = anthropic.Anthropic()

with langfuse.start_as_current_observation(
    as_type="generation",
    name="anthropic-completion",
    model="claude-3-opus-20240229",
    input=[{"role": "user", "content": "Hello, Claude"}]
) as generation:
    response = anthropic_client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello, Claude"}]
    )

    generation.update(
        output=response.content[0].text,
        usage_details={
            "input": response.usage.input_tokens,
            "output": response.usage.output_tokens,
            "cache_read_input_tokens": response.usage.cache_read_input_tokens
            # "total": int,  # if not set, it is derived as the sum of all usage types
        },
        # Optionally, also ingest USD cost. Alternatively, infer it via a model definition in Langfuse.
        cost_details={
            # Here we assume the input and output cost are 1 USD each and half the price for cached tokens.
            "input": 1,
            "cache_read_input_tokens": 0.5,
            "output": 1,
            # "total": float, # if not set, it is derived as the sum of all usage types
        }
    )
```

**JS/TS SDK**

```ts /usageDetails/, /costDetails/
import { startObservation } from "@langfuse/tracing";

const generation = startObservation(
  "llm-call",
  {
    model: "gpt-4",
    input: [{ role: "user", content: "What is the capital of France?" }],
  },
  { asType: "generation" }
);

// ... LLM call logic ...

generation.update({
  usageDetails: {
    input: 10,
    output: 5,
    cache_read_input_tokens: 2,
    some_other_token_count: 10,
    total: 27, // optional, it is derived as the sum of all usage types
  },
  costDetails: {
    // Optional. If omitted, cost is inferred from a model definition.
    input: 1,
    output: 1,
    cache_read_input_tokens: 0.5,
    some_other_token_count: 1,
    total: 3.5,
  },
  output: { content: "The capital of France is Paris." },
});

generation.end();
```

**Other ways to attach usage and cost with the SDK**

You can set `usage_details` and `cost_details` from any observation style, not just manual generations.

**Python SDK**

When using the `@observe()` decorator:

```python
from langfuse import observe, get_client
import anthropic

langfuse = get_client()
anthropic_client = anthropic.Anthropic()

@observe(as_type="generation")
def anthropic_completion(**kwargs):
  # optional, extract some fields from kwargs
  kwargs_clone = kwargs.copy()
  input = kwargs_clone.pop('messages', None)
  model = kwargs_clone.pop('model', None)
  langfuse.update_current_generation(
      input=input,
      model=model,
      metadata=kwargs_clone
  )

  response = anthropic_client.messages.create(**kwargs)

  langfuse.update_current_generation(
      usage_details={
          "input": response.usage.input_tokens,
          "output": response.usage.output_tokens,
          "cache_read_input_tokens": response.usage.cache_read_input_tokens
        },
      cost_details={
          "input": 1,
          "cache_read_input_tokens": 0.5,
          "output": 1,
      }
  )

  # return result
  return response.content[0].text

@observe()
def main():
  return anthropic_completion(
      model="claude-3-opus-20240229",
      max_tokens=1024,
      messages=[
          {"role": "user", "content": "Hello, Claude"}
      ]
  )

main()
```

**JS/TS SDK**

When using the context manager:

```ts /usageDetails/, /costDetails/
import { startActiveObservation, startObservation } from "@langfuse/tracing";

await startActiveObservation("context-manager", async (span) => {
  span.update({
    input: { query: "What is the capital of France?" },
  });

  const generation = startObservation(
    "llm-call",
    {
      model: "gpt-4",
      input: [{ role: "user", content: "What is the capital of France?" }],
    },
    { asType: "generation" }
  );

  // ... LLM call logic ...

  generation.update({
    usageDetails: { input: 10, output: 5, total: 15 },
    costDetails: { input: 1, output: 1, total: 2 },
    output: { content: "The capital of France is Paris." },
  });

  generation.end();
});
```

When using the `observe` wrapper:

```ts /usageDetails/, /costDetails/
import { observe, updateActiveObservation } from "@langfuse/tracing";

async function fetchData(source: string) {
  updateActiveObservation(
    {
      usageDetails: { input: 10, output: 5, total: 15 },
      costDetails: { input: 1, output: 1, total: 2 },
    },
    { asType: "generation" }
  );

  // ... logic to fetch data
  return { data: `some data from ${source}` };
}

const tracedFetchData = observe(fetchData, {
  name: "observe-wrapper",
  asType: "generation",
});

const result = await tracedFetchData("API");
```

You can also update usage and cost later via `generation.update()`.

<a id="usage-details-contract"></a>
### Usage types are mutually exclusive buckets

Langfuse treats every key in `usage_details` as a separate, non-overlapping bucket: each token must be counted in exactly one key. This means that

- `input` excludes any `input_*` values (such as `input_cached_tokens`)
- `output` excludes any `output_*` values (such as `output_reasoning_tokens`)

`total` is the sum of the buckets, not a bucket itself.

If buckets overlap, usage and inferred cost will be counted double, and cost shown in Langfuse overstates what your provider actually charged. Directly ingested `cost_details` are unchanged.

Some provider counts are inclusive. For example, OpenAI input counts include cached tokens. **Inclusive counts must be converted into exclusive buckets before they are stored.**

For example, an OpenAI-style response with 17,903 prompt tokens (of which 17,817 were cache hits) and 188 completion tokens:

| Provider reports (inclusive)                      | Stored in Langfuse (exclusive) |
| ------------------------------------------------- | ------------------------------ |
| `prompt_tokens: 17903`                            | `input: 86`                    |
| `prompt_tokens_details: { cached_tokens: 17817 }` | `input_cached_tokens: 17817`   |
| `completion_tokens: 188`                          | `output: 188`                  |
| `total_tokens: 18091`                             | `total: 18091`                 |

<a id="usage-details-normalization"></a>
#### When Langfuse normalizes usage

| Usage source                                                                                                  | Handling                                                                            |
| ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Langfuse integrations and SDK wrappers, such as the [OpenAI wrapper](https://langfuse.com/integrations/model-providers/openai-py) | Normalized automatically                                                            |
| OpenTelemetry `gen_ai.usage.*` or `llm.token_count.*`                                                         | Cache reads and writes are subtracted from `input`                                  |
| [OpenAI usage schema](#openai-usage-schema)                                                                   | Normalized only when it contains OpenAI usage fields; extra keys make it flat usage |
| Flat `usage_details` / `usageDetails`, including `langfuse.observation.usage_details`                         | Stored unchanged; values must already be exclusive                                  |

<a id="openai-usage-schema"></a>
### Compatibility with OpenAI

For increased compatibility with OpenAI, you can also use the OpenAI Usage schema. Langfuse maps its fields to its own usage types:

| OpenAI field                  | Langfuse usage type |
| ----------------------------- | ------------------- |
| `prompt_tokens`               | `input`             |
| `completion_tokens`           | `output`            |
| `total_tokens`                | `total`             |
| `prompt_tokens_details.*`     | `input_*`           |
| `completion_tokens_details.*` | `output_*`          |

Since OpenAI reports the detail counts inclusively, Langfuse subtracts them from `input` and `output` respectively, so that the stored buckets are [mutually exclusive](#usage-details-contract).

Schema recognition is strict: the usage object must contain **only** the OpenAI usage fields shown below. If it includes any additional key (for example, some gateways append a `cost` field), it is not recognized as OpenAI-style usage and is instead stored verbatim as [flat keys](#usage-details-contract) — without the mapping and without the subtraction.

**Python SDK**

```python
from langfuse import get_client

langfuse = get_client()

with langfuse.start_as_current_observation(
    as_type="generation",
    name="openai-style-generation",
    model="gpt-4o"
) as generation:
    # Simulate LLM call
    # response = openai_client.chat.completions.create(...)

    generation.update(
        usage_details={
            # usage (OpenAI-style schema)
            "prompt_tokens": 10,
            "completion_tokens": 25,
            "total_tokens": 35,
            "prompt_tokens_details": {
                "cached_tokens": 5,
                "audio_tokens": 2,
            },
            "completion_tokens_details": {
                "reasoning_tokens": 15,
            },
        }
    )
```

**JS/TS SDK**

```ts
import { startObservation } from "@langfuse/tracing";

const generation = startObservation(
  "openai-style-generation",
  {
    model: "gpt-4o",
    usageDetails: {
      // usage (OpenAI-style schema)
      prompt_tokens: 10,
      completion_tokens: 25,
      total_tokens: 35,
      prompt_tokens_details: {
        cached_tokens: 5,
        audio_tokens: 2,
      },
      completion_tokens_details: {
        reasoning_tokens: 15,
      },
    },
  },
  { asType: "generation" },
);
generation.end();
```

You can also ingest OpenAI-style usage via `generation.update()` and `generation.end()`.

<a id="troubleshooting"></a>
## Troubleshooting

The `usage not submitted` and `no cost` warnings in a generation's header explain when usage is missing or no model price matched. Hover or focus the warning for links to model settings and the ingestion guide.

If you don't see cost on your generations, check the following:

- **Usage or cost must be present.** Langfuse can only infer cost if usage is ingested. If neither cost nor usage is ingested, no cost is calculated. Check that your integration captures provider usage, or [ingest usage or cost manually](#ingest).
- **The model must match a definition.** Inferred cost requires a model definition whose `match_pattern` matches the generation's `model` value. If no model matches, add a [custom model definition](#custom-model-definitions).
- **Model definition changes only apply to new generations.** If you change or add a model definition, the updated costs are applied only to generations logged afterward.
- **Only `generation` and `embedding` observations track cost.** Other observation types do not carry usage or cost.
- **Gateways:** If you use [OpenRouter](https://langfuse.com/integrations/gateways/openrouter#cost-tracking), Langfuse can directly capture the OpenRouter cost information. If you use LiteLLM, Langfuse directly captures the cost information returned in each LiteLLM response.
