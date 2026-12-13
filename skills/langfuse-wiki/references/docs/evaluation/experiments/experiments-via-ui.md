# Experiments via UI (Prompt Experiments)

You can execute Experiments via UI (also called Prompt Experiments) in the Langfuse UI to test different prompt versions from [Prompt Management](../../prompt-and-skill-management/prompts/overview.md) or language models and compare the results side-by-side.

Optionally, you can use [LLM-as-a-Judge Evaluators](../evaluation-methods/llm-as-a-judge.md) or [code evaluators](../evaluation-methods/code-evaluators.md) to automatically score the responses based on the expected outputs to further analyze the results on an aggregate level.

_[Video: Run a prompt experiment from the UI](https://static.langfuse.com/docs-videos/prompt-experiments.mp4): Datasets > capital-cities > “Run experiment” > “via User Interface” > Configure. Select prompt answer-question, version 3, and model gpt-4.1, keep the dataset capital-cities, skip evaluators, name the run and click “Run Experiment”. A toast confirms the experiment was triggered._

## Why use Prompt Experiments?

- Quickly test different prompt versions or models
- Structure your prompt testing by using a dataset to test different prompt versions and models
- Quickly iterate on prompts through Prompt Experiments
- Optionally use LLM-as-a-Judge or code evaluators to score the responses based on the expected outputs from the dataset
- Prevent regressions by running tests when making prompt changes

Select a **Dataset Version** when configuring the experiment to run against a historical dataset state. If no version is selected, the experiment uses the latest version. See [Run experiments on versioned datasets](datasets.md#run-experiments-on-versioned-datasets).

## Prerequisites

### Create a usable prompt

Create a prompt that you want to test and evaluate. [How to create a prompt?](../../prompt-and-skill-management/get-started/get-started-with-prompts.md)

  **A prompt is usable when:** your prompt has variables that match the dataset
  item keys in the dataset that will be used for the Experiment. See the
  example below.

**Example: Prompt Variables & Dataset Item Keys Mapping**

<br />
**Prompt:**

```bash You are a Langfuse expert. Answer based on:
{{ documentation }}

Question: {{question}}

```

<br />
**Dataset Item:**

```json
{
  "documentation": "Langfuse is an AI Engineering Platform",
  "question": "What is Langfuse?"
}
```

In this example:

- The prompt variable `{{documentation}}` maps to the JSON key `"documentation"`
- The prompt variable `{{question}}` maps to the JSON key `"question"`
- Both keys must exist in the dataset item's input JSON for the experiment to run successfully

**Example: Chat Message Placeholder Mapping**

In addition to variables, you can also map placeholders in chat message prompts to dataset item keys.
This is useful when the dataset item also contains for example a chat message history to use.
Your chat prompt needs to contain a placeholder with a name. Variables within placeholders are not resolved.

**Chat Prompt:**
Placeholder named: `message_history`

**Dataset Item:**

```json
{
  "message_history": [
    {
      "role": "user",
      "content": "What is Langfuse?"
    },
    {
      "role": "assistant",
      "content": "Langfuse is a tool for tracking and analyzing the performance of language models."
    }
  ],
  "question": "What is Langfuse?"
}
```

In this example:

- The chat prompt placeholder `message_history` maps to the JSON key `"message_history"`.
- The prompt variable `{{question}}` maps to the JSON key `"question"` in a variable not within a placeholder message.
- Both keys must exist in the dataset item's input JSON for the experiment to run successfully

### Create a usable dataset

Create a dataset with the inputs and expected outputs you want to use for your prompt experiments. [How to create a dataset?](datasets.md)

  **A dataset is usable when:** [1] the dataset items have JSON objects as input
  and [2] these objects have JSON keys that match the prompt variables of the
  prompt(s) you will use. See the example below.

**Example: Prompt Variables & Dataset Item Keys Mapping**

<br />
**Prompt:**

```bash You are a Langfuse expert. Answer based on:
{{ documentation }}

Question: {{question}}

```

<br />
**Dataset Item:**

```json
{
  "documentation": "Langfuse is an AI Engineering Platform",
  "question": "What is Langfuse?"
}
```

In this example:

- The prompt variable `{{documentation}}` maps to the JSON key `"documentation"`
- The prompt variable `{{question}}` maps to the JSON key `"question"`
- Both keys must exist in the dataset item's input JSON for the experiment to run successfully

### Configure LLM connection

As your prompt will be executed for each dataset item, you need to configure an LLM connection in the project settings. [How to configure an LLM connection?](../../administration/llm-connections.md)

### Optional: Set up evaluators

You can set up an [LLM-as-a-judge evaluator](../evaluation-methods/llm-as-a-judge.md) to score semantic criteria or a [code evaluator](../evaluation-methods/code-evaluators.md) for deterministic checks. Make sure to target experiments and filter for the dataset you want to use.

## Trigger an Experiment via UI (Prompt Experiment)

### Navigate to the dataset
Experiments are currently started from the detail page of a dataset.

- **Navigate to** `Your Project` > `Datasets`
- **Click on** the dataset you want to start an Experiment for

  ![Datasets list with the capital-cities benchmark](../../../assets/images/docs/navigate-to-dataset.png)

### Open the setup page

**Click on** `Run experiment` to open the setup page

  ![Dataset Experiments tab with the Run experiment button](../../../assets/images/docs/trigger-process.png)

**Click on** `Configure` under `via User Interface`.

  ![Run Experiment dialog with via User Interface selected](../../../assets/images/docs/trigger-process-2.png)

### Configure the Experiment

1. **Set** an Experiment name
2. **Select** the prompt you want to use
   - If you only have one piece of dynamic content, we recommend a chat prompt with a static system prompt and a dynamic user message (e.g., full user message as a variable). This ensures you can map your dynamic content as the user message.
   - If you have multiple pieces of dynamic content, we recommend creating a variable in the prompt for each piece of dynamic content. This ensures you can map your dynamic content to the corresponding variable.
3. **Set up or select** the LLM connection you want to use
4. **Select** the dataset you want to use
5. **Optionally configure structured output** - Toggle on to enforce a JSON schema response format
   - Select an existing schema from your project or create a new one
   - Schemas can be created and saved in the [Playground](../../prompt-and-skill-management/features/playground.md) and reused here
   - View/edit schemas using the eye icon next to the schema selector
6. **Optionally select** the evaluator you want to use
7. **Click on** `Create` to trigger the Experiment

  ![Prompt and model configuration for a UI experiment](../../../assets/images/docs/configure_dataset_run.png)

  **Structured output** ensures that LLM responses conform to a specific JSON
  schema. This is useful when you need consistent, parseable outputs for
  evaluation or downstream processing. The same schemas you define in the
  Playground are available for use in experiments.

This will trigger the Experiment and you will be redirected to the Experiments page. The run might take a few seconds or minutes to complete depending on the prompt complexity and dataset size.

### Compare runs

After each Experiment run, you can check the aggregated score in the Experiments table and compare results side-by-side. See [Compare experiments](compare-experiments.md) to select a baseline, inspect regressions, and review individual outputs.

_[Video: Compare experiment runs](https://static.langfuse.com/docs-videos/datasets-compare.mp4): Datasets > capital-cities > “Experiments” tab. Tick three experiments, click “Compare” in the selection bar to see each item's outputs and scores side by side, then click an output to open the item's trace in a side panel and select its generation._

## Related Resources

- If you need to evaluate full application or agent logic (including custom runtime configuration) instead of prompt-only runs, use [Experiments via SDK](experiments-via-sdk.md). You can also trigger an SDK-based evaluation run via the UI with [webhooks](experiments-via-sdk.md#configure-webhook).
- If you emit traces through OpenTelemetry in another language or a custom pipeline, use [Experiments via OpenTelemetry](experiments-via-opentelemetry.md).
