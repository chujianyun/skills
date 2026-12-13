# Evaluate Experiments

This guide walks you through how to set up a dataset, run an experiment on it, and evaluate the results (also called offline evaluation). This is useful for testing changes before you deploy them to production. If you don't yet know what to evaluate, [Choosing what to evaluate](https://langfuse.com/academy/evaluate/choosing-what-to-evaluate) will help you further. For how datasets, experiments, and evaluators fit together, see [Core Concepts](../concepts.md).

  This walkthrough is for running [experiments via SDK](../experiments/experiments-via-sdk.md): you fetch a dataset from Langfuse, run your agent externally and push the results to the Langfuse platform. You can also [run prompt experiments in the UI](../experiments/experiments-via-ui.md), [score traces in the UI](../evaluation-methods/scores-via-ui.md), or [review items in an annotation queue](../evaluation-methods/annotation-queues.md).

h2]:mt-6 [&>h2]:mb-4">

<a id="agentic-installation"></a>
## Agentic installation

Install the [Langfuse Agent Skill](https://github.com/langfuse/skills) to let your coding agent access all Langfuse features.

**Ask your coding agent**

Ask your coding agent to install the skill by pointing to the [GitHub repository](https://github.com/langfuse/skills) and instruct it to evaluate experiments.

```txt filename="Agent instruction"
Install the Langfuse Agent Skill from github.com/langfuse/skills
and use it to create a dataset and evaluate an experiment for this
application with Langfuse.
```

**Langfuse MCP**

_**Requires** an MCP client that supports [MCP skills](https://modelcontextprotocol.io/extensions/skills/overview) (such as Claude Code 2.1.331 or later) and a Langfuse API key._

Connect the [Langfuse MCP server](../../api-and-data-platform/features/mcp-server.md#bundled-skills) to load the bundled skill automatically:

```bash
export LANGFUSE_SECRET_KEY="sk-lf-..."
# EU region
export LANGFUSE_HOST="https://cloud.langfuse.com"
# US region: https://us.cloud.langfuse.com
# Japan region: https://jp.cloud.langfuse.com
# HIPAA region: https://hipaa.cloud.langfuse.com
# Self-hosted: your deployment URL

claude mcp add --transport http langfuse "$LANGFUSE_HOST/api/public/mcp" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY"
```

For other MCP clients, see [MCP server setup](../../api-and-data-platform/features/mcp-server.md#set-up).

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate experiments for this application with Langfuse.
```

**Cursor plugin**

Langfuse has a [Cursor Plugin](https://cursor.com/docs/plugins) that includes the skill automatically.

  [Install Plugin in Cursor](https://cursor.com/marketplace/langfuse)

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate experiments for this application with Langfuse.
```

**Manual installation**

Install via npm ([skills CLI](https://www.npmjs.com/package/skills)):

```bash
npx skills add langfuse/skills --skill "langfuse"
```

If you want to target a specific agent directly:

```bash
npx skills add langfuse/skills --skill "langfuse" --agent "<agent-id>"
```

**Alternatively you can manually clone the skill**

1. Clone repo somewhere stable

```bash
git clone https://github.com/langfuse/skills.git /path/to/langfuse-skills
```

2. Make sure your agent's skills dir exists

```bash
mkdir -p /path/to/<agent-skill-root>/skills
```

3. Symlink the skill folder

```bash
ln -s /path/to/langfuse-skills/skills/langfuse /path/to/<agent-skill-root>/skills/langfuse
```

Then prompt your agent:

```txt filename="Agent instruction"
Evaluate experiments for this application with Langfuse.
```

<a id="manual-setup"></a>
## Manual setup

Running experiments to test the performance of your system has three aspects:

- **Dataset**: Test cases with inputs and expected outputs
- **Experiment condition**: The application variation or model call you want to test
- **Evaluators**: Functions that score the output

  This guide uses the current Langfuse SDKs: **Python SDK v5** and **JS/TS SDK v6**. Both use Langfuse's OpenTelemetry-based tracing and the current experiment runner, and the code also works with Python SDK v4 and JS/TS SDK v5. If you use an older SDK, see the [upgrade paths](../../observability/sdks/upgrade-path/index.md) ([Python v4 → v5](../../observability/sdks/upgrade-path/python-v4-to-v5.md), [JS/TS v5 → v6](../../observability/sdks/upgrade-path/js-ts-v5-to-v6.md)).

<a id="sdk-create-project"></a>
### Create a project and get API keys

1. [Create a Langfuse account](https://langfuse.com/cloud) or [self-host Langfuse](https://langfuse.com/self-hosting).
2. Create a project and open **Settings → API Keys**.
3. Create an API key for your model provider. This example uses [OpenAI](https://platform.openai.com/api-keys).

Set the keys as environment variables:

```bash
export LANGFUSE_PUBLIC_KEY="<your-project-id>"
export LANGFUSE_SECRET_KEY="sk-lf-..."
export LANGFUSE_BASE_URL="https://cloud.langfuse.com"
export OPENAI_API_KEY="sk-..."
```

Use the base URL for your [Langfuse Cloud data region](https://langfuse.com/security/data-regions) or self-hosted deployment.

<a id="sdk-install"></a>
### Install the SDKs

**Python SDK**

```bash
pip install langfuse openai
```

**JS/TS SDK**

```bash
# pnpm
pnpm add @langfuse/client @langfuse/openai @langfuse/otel "@opentelemetry/sdk-node@>=0.202.0 <0.300.0" openai tsx

# npm
npm install @langfuse/client @langfuse/openai @langfuse/otel "@opentelemetry/sdk-node@>=0.202.0 <0.300.0" openai tsx
```

<a id="sdk-create-dataset"></a>
### Create the dataset

A dataset is a collection of test cases. Each item has an input and, optionally, an expected output that evaluators can compare against. A first dataset might have a handful of representative cases; later you can grow it as you learn what fails.

In the example below we add five questions about San Francisco tourist sites.

**Python SDK**

Run this setup script once; the experiment script in the next step reuses the stored dataset.

```python filename="seed_dataset.py"
from langfuse import get_client

langfuse = get_client()
dataset_name = "san-francisco-sites"

langfuse.create_dataset(
    name=dataset_name,
    description="Questions and expected answers about sites in San Francisco",
)

items = [
    {
        "id": "evaluation-quickstart-sf-golden-gate-bridge",
        "input": {
            "question": "Which red-orange suspension bridge connects San Francisco with Marin County?"
        },
        "expected_output": "Golden Gate Bridge",
    },
    {
        "id": "evaluation-quickstart-sf-alcatraz-island",
        "input": {
            "question": "Which island in San Francisco Bay is home to a former federal prison?"
        },
        "expected_output": "Alcatraz Island",
    },
    {
        "id": "evaluation-quickstart-sf-palace-of-fine-arts",
        "input": {
            "question": "Which Beaux-Arts landmark in the Marina District features a rotunda beside a lagoon?"
        },
        "expected_output": "Palace of Fine Arts",
    },
    {
        "id": "evaluation-quickstart-sf-coit-tower",
        "input": {
            "question": "Which Art Deco tower stands on Telegraph Hill?"
        },
        "expected_output": "Coit Tower",
    },
    {
        "id": "evaluation-quickstart-sf-lombard-street",
        "input": {
            "question": "Which San Francisco street is famous for a steep block with eight hairpin turns?"
        },
        "expected_output": "Lombard Street",
    },
]

for item in items:
    langfuse.create_dataset_item(dataset_name=dataset_name, **item)

print(f"Created {dataset_name} with {len(items)} items")
```

Run the setup script:

```bash
python seed_dataset.py
```

**JS/TS SDK**

Run this setup script once; the experiment script in the next step reuses the stored dataset.

```typescript filename="seed-dataset.ts"
import { LangfuseClient } from "@langfuse/client";

const langfuse = new LangfuseClient();
const datasetName = "san-francisco-sites";

const items = [
  {
    id: "evaluation-quickstart-sf-golden-gate-bridge",
    input: {
      question:
        "Which red-orange suspension bridge connects San Francisco with Marin County?",
    },
    expectedOutput: "Golden Gate Bridge",
  },
  {
    id: "evaluation-quickstart-sf-alcatraz-island",
    input: {
      question:
        "Which island in San Francisco Bay is home to a former federal prison?",
    },
    expectedOutput: "Alcatraz Island",
  },
  {
    id: "evaluation-quickstart-sf-palace-of-fine-arts",
    input: {
      question:
        "Which Beaux-Arts landmark in the Marina District features a rotunda beside a lagoon?",
    },
    expectedOutput: "Palace of Fine Arts",
  },
  {
    id: "evaluation-quickstart-sf-coit-tower",
    input: {
      question: "Which Art Deco tower stands on Telegraph Hill?",
    },
    expectedOutput: "Coit Tower",
  },
  {
    id: "evaluation-quickstart-sf-lombard-street",
    input: {
      question:
        "Which San Francisco street is famous for a steep block with eight hairpin turns?",
    },
    expectedOutput: "Lombard Street",
  },
];

async function main() {
  await langfuse.api.datasets.create({
    name: datasetName,
    description: "Questions and expected answers about sites in San Francisco",
  });

  for (const item of items) {
    await langfuse.dataset.createItem({
      datasetName,
      ...item,
    });
  }

  console.log(`Created ${datasetName} with ${items.length} items`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
```

Run the setup script:

```bash
npx tsx seed-dataset.ts
```

**Langfuse UI**

In the Langfuse UI, go to [**Datasets**](https://cloud.langfuse.com/project/~/datasets) and click `+ New dataset`. Name it `san-francisco-sites` if you want to run the example experiment in the next step without changing the script.

  ![New dataset button](../../../assets/images/docs/create_dataset.png)

Add items one by one, import a CSV, or add cases from existing traces. For the San Francisco example, each item's `input` is a question and the `expected output` is the site name. Use any number of items — and any input shape — that matches your own use case.

**Add item**

_[Video: Add a dataset item manually](https://static.langfuse.com/docs-videos/dataset-item-create.mp4): Datasets > san-francisco-sites. Click “New item”, enter the question “Which Art Deco tower stands on Telegraph Hill?” as Input and “Coit Tower” as Expected output, then click “Add to dataset”. The item appears at the top of the Items table._

**Import CSV**

_[Video: Import dataset items from CSV](https://static.langfuse.com/docs-videos/dataset-item-upload.mp4): An empty dataset > “Upload CSV”: choose a CSV file, then drag the CSV columns input, expected_output and metadata onto the Input, Expected Output and Metadata fields under “Map to Dataset Items” and click “Import”. The rows appear as dataset items._

**Add from trace**

_[Video: Add a generation to a dataset](https://static.langfuse.com/docs-videos/datasets-add-from-trace.mp4): Trace detail with the generate-reply generation selected. Click “Add to” in the observation header > “Dataset” > support-replies. The “Add item to datasets” dialog opens prefilled with the generation's input and output as expected output; click “Add to dataset”._

See [Datasets](../experiments/datasets.md) for CSV import, adding items from traces, and dataset versions.

When you create items via the SDK, dataset item IDs are stable, so adding an item with the same ID updates it instead of creating a duplicate.

<a id="sdk-run-experiment"></a>
### Run an experiment

The SDK runs your existing application against each dataset item. Your application stays in its own environment, with access to its tools, retrieval logic, and dependencies. A task function maps each item to your application's inputs and returns its output for evaluation. If you only need to test a prompt + model combination, you can also run [prompt experiments in the UI](../experiments/experiments-via-ui.md).

  You can still start an SDK experiment from the UI by [configuring a webhook](../experiments/experiments-via-sdk.md#configure-webhook) to trigger external execution.

The example below uses a small `answer_question` / `answerQuestion` application function to keep the script runnable. In your project, import your existing application function in its place and keep the task as a thin adapter. Pass all inputs your application needs; evaluate the output from the same code path you use in production. The evaluator returns `1` when that output exactly matches the expected site name and `0` otherwise.

**Python SDK**

```python filename="sf_sites.py"
from langfuse import Evaluation, get_client
from langfuse.openai import OpenAI

langfuse = get_client()
client = OpenAI()


def answer_question(question: str):
    # Sample application. Replace with an import of your existing application.
    response = client.responses.create(
        model="gpt-5-mini",
        input=[
            {
                "role": "system",
                "content": "Answer the question about a site in San Francisco.",
            },
            {"role": "user", "content": question},
        ],
    )
    return response.output_text


def application_task(*, item, **kwargs):
    # Adapt the dataset input to your application's function signature.
    return answer_question(item.input["question"])


def exact_match(*, output, expected_output, **kwargs):
    return Evaluation(
        name="exact_match",
        value=1.0 if output == expected_output else 0.0,
    )


try:
    dataset = langfuse.get_dataset("san-francisco-sites")
    result = dataset.run_experiment(
        name="San Francisco sites",
        run_name="San Francisco sites v1",
        description="First prompt for answering questions about San Francisco sites",
        task=application_task,
        evaluators=[exact_match],
    )

    print(result.format())
finally:
    # Required for short-lived processes so all traces reach Langfuse.
    langfuse.flush()
```

Run the experiment:

```bash
python sf_sites.py
```

**JS/TS SDK**

```typescript filename="sf-sites.ts"
import { LangfuseClient, type Evaluator } from "@langfuse/client";
import { observeOpenAI } from "@langfuse/openai";
import { LangfuseSpanProcessor } from "@langfuse/otel";
import { NodeSDK } from "@opentelemetry/sdk-node";
import OpenAI from "openai";

const otelSdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});
otelSdk.start();

const langfuse = new LangfuseClient();
const client = observeOpenAI(new OpenAI());

// Sample application. Replace with an import of your existing application.
async function answerQuestion(question: string): Promise<string> {
  const response = await client.responses.create({
    model: "gpt-5-mini",
    input: [
      {
        role: "system",
        content: "Answer the question about a site in San Francisco.",
      },
      { role: "user", content: question },
    ],
  });
  return response.output_text;
}

const exactMatch: Evaluator = async ({ output, expectedOutput }) => ({
  name: "exact_match",
  value: output === expectedOutput ? 1 : 0,
});

async function main() {
  const dataset = await langfuse.dataset.get("san-francisco-sites");

  const result = await dataset.runExperiment({
    name: "San Francisco sites",
    runName: "San Francisco sites v1",
    description:
      "First prompt for answering questions about San Francisco sites",
    task: async (item) => {
      const { question } = item.input as { question: string };
      // Adapt the dataset input to your application's function signature.
      return answerQuestion(question);
    },
    evaluators: [exactMatch],
  });

  console.log(await result.format({ includeItemResults: true }));
}

main()
  .catch((error) => {
    console.error(error);
    process.exitCode = 1;
  })
  // Required for short-lived processes so all traces reach Langfuse.
  .finally(() => otelSdk.shutdown());
```

Run the experiment:

```bash
npx tsx sf-sites.ts
```

The experiment runner handles concurrent execution, traces each task, attaches evaluator scores, and creates a dataset run that you can inspect and compare in Langfuse.

For a worked example that reuses deterministic checks, compares application versions, and adds a CI gate, see [Evaluate an existing application](https://langfuse.com/resources/engineering/evaluate-existing-application).

<a id="sdk-view-results"></a>
### View the results

The formatted terminal output includes the experiment summary and a link to the dataset run. You can also open [**Experiments**](https://cloud.langfuse.com/project/~/experiments) in Langfuse.

For each item, you can inspect:

- The dataset input and expected output
- The model's response
- The exact-match score
- The traced OpenAI call, including latency, token usage, and cost

<a id="sdk-iterate"></a>
### Improve the prompt and compare

Exact match is intentionally strict. An answer such as `The answer is Coit Tower.` receives `0` because it does not exactly equal `Coit Tower`.

Change the run name to `San Francisco sites v2` and replace the system message with:

```text
Answer the question about a site in San Francisco. Return only the site's official name, with no additional text or punctuation.
```

Run the script again. Both runs use the same stored dataset, so you can compare aggregate scores and individual outputs side by side in the Experiments view.

<a id="faq"></a>
## FAQ

### What if the dataset already exists?

The setup script creates the dataset and is intended to run once. If `san-francisco-sites` already exists, skip the dataset creation call and keep the item-creation loop. Stable item IDs make those calls safe to repeat.

### Why is the experiment missing traces?

Check your Langfuse environment variables. For Python, keep `langfuse.flush()` at the end of the script. For JS/TS, keep `otelSdk.shutdown()` so the short-lived process exports all buffered spans before it exits.

### Why are some exact-match scores zero?

Open the affected item and compare the model output with the expected output. Capitalization, extra words, and punctuation all cause exact match to fail. This is useful for deterministic output contracts; use [LLM-as-a-Judge](../evaluation-methods/llm-as-a-judge.md) when correctness requires semantic judgment.

[Ask another question](../../ask-ai.md)

## Next steps

- Learn how [datasets and dataset versions](../experiments/datasets.md) support reproducible tests.
- Compare prompts and models without writing a task function using [experiments via UI](../experiments/experiments-via-ui.md).
- Explore the full [experiment runner SDK](../experiments/experiments-via-sdk.md), including async evaluators, concurrency, and run-level metrics.
- Add [experiments to CI/CD](../experiments/experiments-in-ci-cd.md) to catch regressions before deployment.
- [Write evaluators you can trust](https://langfuse.com/academy/evaluate/writing-evaluators).
- Choose between [code evaluators](../evaluation-methods/code-evaluators.md), [LLM-as-a-Judge](../evaluation-methods/llm-as-a-judge.md), and human review for your application.
