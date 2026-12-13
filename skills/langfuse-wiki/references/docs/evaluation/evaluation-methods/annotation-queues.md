<a id="annotation-queues"></a>
# Annotation Queues

Annotation Queues are a manual [evaluation method](../concepts.md#evaluation-methods) which is built for domain experts to add [scores](../scores/overview.md) and comments to traces, observations or sessions.

_[Video: Create and work an annotation queue](https://static.langfuse.com/docs-videos/2025-12-19-annotation-queues.mp4): Human Annotation > “New queue”: name it “Error Analysis”, add the “First Pass” score config and click “Create queue”. In Tracing, select three traces, choose “Add to Annotation Queue” in the selection bar and pick “Error Analysis”. Open the queue with “Process queue” and annotate the first item in the Annotate panel._

## Why use Annotation Queues?

- Manually explore application results and add scores and comments to them
- Allow domain experts to add scores and comments to a subset of traces
- Add [corrected outputs](../../observability/features/corrections.md) to capture what the model should have generated
- Align your LLM-as-a-Judge evaluation with human annotation: measure agreement in [Score Analytics](../scores/analytics.md#human-vs-ai-annotation-agreement) and [calibrate the judge](https://langfuse.com/guides/llm-as-a-judge-calibration-skill) against your reviewers' labels

## Set up step-by-step

### Create a new Annotation Queue

- Click on `New Queue` to create a new queue.
- Select the [`Score Configs`](../scores/data-model.md#score-config) you want to use for this queue.
- Set the `Queue name` and `Description` (optional).
- Assign users to the queue (optional).

An Annotation Queue requires a score config that defines the scoring dimensions for the annotation tasks. See [how to create and manage Score Configs](https://langfuse.com/faq/all/manage-score-configs#create-a-score-config) for details.

### Add Traces, Observations or Sessions to the Queue

Once you have created annotation queues, you can assign traces, observations or sessions to them.

**Bulk Selection**

To add multiple traces, sessions or observations to a queue:

1. Select Traces, Observations or Sessions via the checkboxes.
2. Click on the "Actions" dropdown menu
3. Click on `Add to queue` to add the selected traces, sessions or observations to the queue.
4. Select the queue you want to add the traces, sessions or observations to.

  ![Annotate](../../../assets/images/docs/add_multiple_items_to_queue.png)

**Single Item**

To add single traces, sessions or observations:

1. Click on the `Annotate` dropdown
2. Select the queue you want to add the trace, session or observation to

![Annotate](../../../assets/images/docs/add_to_queue.png)

### Process Annotation Queue

You will see an annotation task for each item in the queue.

1. On the `Annotate` Card add scores on the defined dimensions
2. Click on `Complete + next` to move to the next annotation task or finish the queue

<a id="keyboard-shortcuts"></a>
## Keyboard shortcuts

Processing a queue is fully keyboard-driven, so you can score items without reaching for the mouse. The shortcuts follow a navigate-then-edit model and are suppressed while you are typing in a text field or while a dialog or dropdown is open. Press `?` in the queue to open the in-app cheatsheet.

| Key                    | Action                                                  |
| ---------------------- | ------------------------------------------------------- |
| `→` / `←`              | Next / previous item in the queue                       |
| `↑` / `↓`              | Move between score fields (wraps at the ends)           |
| `1`–`9`                | Select the Nth option on a categorical or boolean field |
| `Enter`                | Commit the current value, or open a dropdown            |
| `Esc`                  | Leave a text field and return to field navigation       |
| `Cmd`/`Ctrl` + `Enter` | Complete the item and advance to the next               |
| `?`                    | Open the keyboard shortcuts cheatsheet                  |

Number badges appear on categorical options when a field is focused, and the `⌘↵` / `Ctrl↵` hint is shown on the **Mark Completed** button. The score-field shortcuts (`↑`/`↓`, `1`–`9`, `Enter`, `Esc`) also work in the inline **Annotate** drawer on trace, observation, and session pages; the queue navigation keys (`→`/`←`, `Cmd`/`Ctrl` + `Enter`) apply when processing a queue.

## Manage Annotation Queues via API

You can manage annotation queues via the [API](https://api.reference.langfuse.com/#tag/annotationqueues/GET/api/public/annotation-queues). This allows for scaling and automating your annotation workflows or using Langfuse as the backbone for a [custom vibe coded annotation tool](https://langfuse.com/blog/2025-11-25-vibe-coding-custom-annotation-ui).
