# Evaluation Overview

Evals give you a repeatable check of your LLM application's behavior. You replace guesswork with data, and catch regressions before you ship a change.

  ![Langfuse experiment comparison showing scored results alongside an experiment item trace with its input and output.](../../assets/images/docs/experiment-comparison-peek-view.png)

Evaluation runs across most of the [AI engineering loop](https://langfuse.com/academy/ai-engineering-loop): you score production traffic, turn interesting examples into datasets, run experiments to compare changes, and judge the results with manual or automated evaluators. This covers both **evaluating production traffic** and **evaluating experiments** (also called online and offline evaluation).

The AI Engineering Loop:

- [Trace](https://langfuse.com/academy/tracing): traces, sessions, agents, prompts
- [Monitor](https://langfuse.com/academy/monitoring): dashboards, LLM-as-judge, feedback
- [Build datasets](https://langfuse.com/academy/datasets): datasets, features-as-tests
- [Experiment](https://langfuse.com/academy/experiments): prompts, models, code variants
- [Evaluate](https://langfuse.com/academy/evaluate): judges, custom evals, annotation

In production, trace and monitor your application, and iterate directly on what monitoring surfaces. During development, build datasets, then experiment and evaluate, iterating until a change is good enough. Deploy it, and the loop starts again with new traces.

[**Watch this walkthrough**](https://langfuse.com/watch-demo) of Langfuse Evaluation and how to use it to improve your LLM application.

## Getting Started

You can evaluate both:

- [production traffic](get-started/evaluate-production-traffic.md) to measure quality continuously and track trends over time.
- [experiments](get-started/evaluate-experiments.md) on a dataset to make sure your changes are ready for production, like catching regressions as [part of your CI](experiments/experiments-in-ci-cd.md).

For more information on how evaluators, scores, datasets, and experiments fit together, read [Core Concepts](concepts.md).

If you're looking for another specific workflow, use the table below to find the right feature page:

| If you want to...                                   | Use this Langfuse feature                                                                                                                                                                                                                   |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Review and rate traces manually                     | [Annotation Queues](evaluation-methods/annotation-queues.md), [Scores via UI](evaluation-methods/scores-via-ui.md)                                                                                              |
| Hand experiment answers to a QA team                | [Review experiment answers](evaluation-methods/annotation-queues.md), [Share comparison results](experiments/compare-experiments.md#share-results)                                    |
| Collect feedback from your end users                | [User Feedback](../observability/features/user-feedback.md)                                                                                                                                                                                 |
| Leave open-ended notes on traces                    | [Text scores](scores/overview.md#score-types), [Annotation Queues](evaluation-methods/annotation-queues.md)                                                                                                     |
| Build a reusable set of test cases                  | [Datasets](experiments/datasets.md)                                                                                                                                                                                           |
| Compare prompt, model, or code changes side by side | [Experiments via UI](experiments/experiments-via-ui.md), [Experiments via SDK](experiments/experiments-via-sdk.md), [Experiments via OpenTelemetry](experiments/experiments-via-opentelemetry.md) |
| Block deploys on regressions                        | [CI/CD experiments](experiments/experiments-in-ci-cd.md)                                                                                                                                                                         |
| Reuse checks in your application or CI process      | [Evaluate an existing application](https://langfuse.com/resources/engineering/evaluate-existing-application)                                                                                                                                                    |
| Run deterministic checks                            | [Code Evaluators](evaluation-methods/code-evaluators.md)                                                                                                                                                                      |
| Automatically evaluate production traffic           | [LLM-as-a-Judge](evaluation-methods/llm-as-a-judge.md), [Decision-model evaluators](evaluation-methods/decision-model-evaluators.md), [Scores via API/SDK](evaluation-methods/scores-via-api-sdk.md)            |
| Check that an LLM judge agrees with human labels    | [Calibrate your LLM-as-a-judge](https://langfuse.com/guides/llm-as-a-judge-calibration-skill), [Score Analytics](scores/analytics.md#human-vs-ai-annotation-agreement)                                                                      |
| See how scores trend over time                      | [Score Analytics](scores/analytics.md), [custom dashboards](../metrics/features/custom-dashboards.md)                                                                                                                   |

Already know what you're looking for? Browse _Evaluation Methods_ and _Experiments_ in the sidebar.
