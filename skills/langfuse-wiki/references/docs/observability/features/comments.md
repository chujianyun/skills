# Comments

Comments enable teams to add contextual notes and discussions directly to traces, observations, sessions, and prompts within Langfuse. This feature facilitates collaboration by allowing team members to:

- Flag issues or anomalies in specific traces
- Share insights about particular model outputs
- Document edge cases and debugging notes
- Coordinate on prompt improvements
- Leave feedback during development and review cycles

  ![Comments with @mentions and reactions](../../../assets/images/changelog/2025-10-29-comment-mentions.png)

## Supported Object Types

Comments can be added to the following Langfuse objects:

- **Traces** - Comment on whole traces
- **[Observations](../concepts.md#observations-traces-and-sessions)** - Add notes to specific LLM calls, tool calls, or other steps
- **Sessions** - Discuss user interaction patterns
- **Prompts** - Collaborate on prompt versions and improvements

## Adding Comments

**Langfuse UI**

Each supported object page displays a comment button in the interface. The button shows:

- The current comment count (capped at "99+" for readability)
- A disabled state if you don't have read permissions
- An active state when comments are available or you can create them

Clicking the comment button opens a side drawer containing:

1. **Comment Thread** - All existing comments displayed chronologically
2. **Composer** - Text area for writing new comments (if you have write permissions)
3. **Markdown** - Support basic markdown formatting
4. **@Mentions** - Tag team members in comments using @mentions
5. **Reactions** - Add emoji reactions to comments

  Comment authors can only delete their own comments. Project admins cannot
  delete other users' comments through the UI.

**API**

The Comments API allows programmatic access to create and retrieve comments. All endpoints follow the standard Langfuse API patterns.

```http
GET /api/public/comments
GET /api/public/comments/{commentId}
POST /api/public/comments
```

**[API Reference](https://api.reference.langfuse.com/#tag/comments/post/api/public/comments)**

  Comments are not included in [exports](../../api-and-data-platform/features/export-from-ui.md). To export reviewer notes, add them as a [score comment or `TEXT` score](../../evaluation/scores/overview.md#score-comments).

## @Mentions

You can tag team members in comments using @mentions to notify them about important findings or discussions. This is especially useful when you need someone's attention on a specific trace, observation, or issue.

### How to Use @Mentions

1. Start typing `@` in the comment composer
2. An autocomplete menu appears showing all project members
3. Select a team member from the list or continue typing to filter
4. The mention is inserted into your comment as a clickable badge

### Email Notifications

When you mention someone in a comment:

- They receive an email notification with the comment content and context
- The email includes a direct link to the object (trace, observation, session, or prompt)
- Users can manage their notification preferences per project

### Managing Notification Preferences

Team members can control when they receive email notifications for mentions:

- Navigate to project settings to configure notification preferences
- Choose to enable or disable mention notifications per project
- Preferences apply to all future mentions in that project

  Only project members can be mentioned in comments. The autocomplete menu
  automatically filters to show only users who have access to the current
  project.

## Reactions

Add emoji reactions to comments for quick acknowledgments without writing a full response. Reactions are a lightweight way to show agreement, appreciation, or simply acknowledge that you've seen a comment.

### How to Add Reactions

- Hover over any comment to reveal the reaction button
- Click to select an emoji from the reaction picker
- Your reaction appears next to the comment with your name
- Click your existing reaction again to remove it

Reactions help keep comment threads focused while still allowing team members to provide quick feedback and show engagement with the discussion.

## Commenting on Specific Text

You can also add comments anchored to specific text within trace and observation input, output, or metadata fields - similar to Google Docs.

1. Use the "JSON Beta" view of a trace or observation
2. Select the text you want to comment on
3. Click the comment button that appears
4. Your comment will be anchored to that exact selection and shown on hover

_[Video: Comment on selected output text](https://static.langfuse.com/docs-videos/inline-comments.mp4): Trace view with the Raw, Optimized JSON view of the output. Select the text “600 requests per minute” and click “Comment”. In the comment box, @-tag your colleague, write the question and click “Comment”. Then add a reaction to the comment._

This makes it easier to discuss specific parts of LLM responses or flag exact issues with teammates.

Note: if the trace or observation data is updated after a comment was created, the comment becomes "detached" with a visual indicator showing the reference may have changed.
