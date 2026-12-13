# Manual Scores via UI

Adding [scores](../scores/overview.md) via the UI is a manual [evaluation method](../concepts.md#evaluation-methods). It is used to collaboratively annotate traces, sessions and observations with evaluation scores.

_[Video: Score a generation manually](https://static.langfuse.com/docs-videos/2025-12-19-manual-scoring.mp4): Trace detail with a generation selected. Click “Annotate” in the observation header, use “Add score” to add the Accuracy and Helpfulness score configs, pick “Correct” for Accuracy and enter 4 for Helpfulness. Scores save automatically._

You can also use [Annotation Queues](annotation-queues.md) to streamline working through reviewing larger batches of traces, sessions and observations.

## Why manually adding scores via UI?

- Allow multiple team members to manually review data and improve accuracy through diverse expertise.
- Standardized score configurations and criteria ensure consistent data labeling across different workflows and scoring types.
- Human baselines provide a reference point for benchmarking other scores and curating high-quality datasets from production logs.

## Set up step-by-step

### Create a Score Config

To add scores in the UI, you need to have at least one Score Config set up. See [how to create and manage Score Configs](https://langfuse.com/faq/all/manage-score-configs) for details.

### Add Scores

On a Trace, Session or Observation detail view click on `Annotate` to open the annotation form.

![Annotate](../../../assets/images/docs/trigger_annotation.png)

### Select Score Configs to use

![Annotate](../../../assets/images/docs/select_score_configs.png)

### Set Score values

![Annotate](../../../assets/images/docs/set_score_values.png)

### Add score comment (Optional)

![Annotate](../../../assets/images/docs/scores_comment.png)

### See the Scores

To see your newly added scores on traces or observations, **click on** the `Scores` tab on the trace or observation detail view.

  ![Detail scores table](../../../assets/images/docs/see_created_scores.png)

<a id="add-scores-to-experiments"></a>
## Add scores to experiments

When running [experiments via UI](../experiments/experiments-via-ui.md) or via [SDK](../experiments/experiments-via-sdk.md), you can annotate results directly from the experiment compare view.

**Prerequisites:**
- Set up [score configurations](https://langfuse.com/faq/all/manage-score-configs) for the dimensions you want to evaluate
- Execute an [experiment via UI](../experiments/experiments-via-ui.md) or [SDK](../experiments/experiments-via-sdk.md) to generate results to review

  ![Annotate from compare view](../../../assets/images/changelog/2025-10-23-annotate-compare-view-overview.png)

The compare view maintains full experiment context: Inputs, outputs, and automated scores, while you review each item. Summary metrics update as you add annotation scores, allowing you to track progress across the experiment.
