# Role-Based Access Controls in Langfuse

The role-based access control (RBAC) in Langfuse is based on users, organizations, projects, and roles:

- `Users` are [authenticated](authentication-and-sso.md) individuals who access Langfuse
- `Organizations` are the top-level entities that contain projects.
- `Projects` group all Langfuse data to allow for fine-grained role-based access control (RBAC).
- `Roles` define the permissions of users within an organization and project:
  - By default, users get assigned a role on the organizational level.
  - For more fine-grained control, users can be assigned project-roles. This is useful when you want to differentiate permissions for different projects within the same organization.

`API Keys` are used to authenticate with the Langfuse API. They are associated with a project and can be used to access the project's data programmatically. API keys are not tied to a user.

```mermaid
graph LR
  A["User (via UI)"] -->|role| B[Organization]
  B -->|1:n| C[Projects]
  A -.->|optional: project-role| C
  D[API Keys] -->|n:1| C
```

## Access Organizations and Projects

You can easily switch between organizations and projects using the dropdowns in the top navigation bar.

_[Video: Switch organizations and projects](https://static.langfuse.com/docs-videos/project_menu.mp4): Breadcrumb at the top left. Click the organization name (Acme Corp) to list your organizations and “New Organization”, then click the project name (customer-support) to list the organization's projects and “New Project”._

## Roles and Scopes

- `Owner`: has all permissions
- `Admin`: can edit the project settings and grant access to other users
- `Member`: can view all metrics & create scores, but cannot configure the project
- `Viewer`: view-only access to the project and organization, most of the configuration is hidden
- `None`: no default access to the organization, to be used when user should have access to a single project only
- `AI Gateway` (organization only): can call the [AI Gateway](../ai-gateway/overview.md), manage their own gateway keys, and see [analytics](../ai-gateway/features/analytics.md) of their own usage, with no access to projects or other organization settings. Shown when the gateway is available to the organization.

### Organization-level scopes

| Role | Scopes |
|---|---|
| OWNER | `gateway:invoke`, `gateway:manage`, `gateway:read`, `langfuseCloudBilling:CRUD`, `orgAuditLogs:read`, `organization:CRUD_apiKeys`, `organization:delete`, `organization:update`, `organizationLlmApiKeys:CUD`, `organizationLlmApiKeys:read`, `organizationMembers:CUD`, `organizationMembers:read`, `organizationModels:CUD`, `organizationModels:read`, `projects:create`, `projects:transfer_org` |
| ADMIN | `gateway:invoke`, `gateway:manage`, `gateway:read`, `orgAuditLogs:read`, `organization:update`, `organizationLlmApiKeys:CUD`, `organizationLlmApiKeys:read`, `organizationMembers:CUD`, `organizationMembers:read`, `organizationModels:CUD`, `organizationModels:read`, `projects:create`, `projects:transfer_org` |
| MEMBER | `gateway:invoke`, `gateway:read`, `organizationMembers:read` |
| VIEWER | `gateway:read` |
| NONE | — |
| AI_GATEWAY | `gateway:invoke`, `gateway:read` |

### Project-level scopes

| Role | Scopes |
|---|---|
| OWNER | `TableViewPresets:CUD`, `TableViewPresets:read`, `alerts:CUD`, `alerts:read`, `annotationQueueAssignments:CUD`, `annotationQueueAssignments:read`, `annotationQueues:CUD`, `annotationQueues:read`, `apiKeys:CUD`, `apiKeys:read`, `automations:CUD`, `automations:read`, `batchExports:create`, `batchExports:read`, `comments:CUD`, `comments:read`, `dashboards:CUD`, `dashboards:read`, `datasets:CUD`, `datasets:read`, `evalDefaultModel:CUD`, `evalDefaultModel:read`, `evalJobExecution:read`, `evaluationRule:CUD`, `evaluationRule:read`, `evaluator:CUD`, `evaluator:read`, `integrations:CRUD`, `llmApiKeys:create`, `llmApiKeys:delete`, `llmApiKeys:read`, `llmApiKeys:update`, `llmSchemas:CUD`, `llmSchemas:read`, `llmTools:CUD`, `llmTools:read`, `models:CUD`, `objects:bookmark`, `objects:publish`, `objects:tag`, `playground:execute`, `project:delete`, `project:read`, `project:update`, `projectAuditLogs:read`, `projectMembers:CUD`, `projectMembers:read`, `promptExperiments:CUD`, `promptExperiments:read`, `promptProtectedLabels:CUD`, `prompts:CUD`, `prompts:read`, `scoreConfigs:CUD`, `scoreConfigs:read`, `scores:CUD`, `traces:delete` |
| ADMIN | `TableViewPresets:CUD`, `TableViewPresets:read`, `alerts:CUD`, `alerts:read`, `annotationQueueAssignments:CUD`, `annotationQueueAssignments:read`, `annotationQueues:CUD`, `annotationQueues:read`, `apiKeys:CUD`, `apiKeys:read`, `automations:CUD`, `automations:read`, `batchExports:create`, `batchExports:read`, `comments:CUD`, `comments:read`, `dashboards:CUD`, `dashboards:read`, `datasets:CUD`, `datasets:read`, `evalDefaultModel:CUD`, `evalDefaultModel:read`, `evalJobExecution:read`, `evaluationRule:CUD`, `evaluationRule:read`, `evaluator:CUD`, `evaluator:read`, `integrations:CRUD`, `llmApiKeys:create`, `llmApiKeys:delete`, `llmApiKeys:read`, `llmApiKeys:update`, `llmSchemas:CUD`, `llmSchemas:read`, `llmTools:CUD`, `llmTools:read`, `models:CUD`, `objects:bookmark`, `objects:publish`, `objects:tag`, `playground:execute`, `project:read`, `project:update`, `projectAuditLogs:read`, `projectMembers:CUD`, `projectMembers:read`, `promptExperiments:CUD`, `promptExperiments:read`, `promptProtectedLabels:CUD`, `prompts:CUD`, `prompts:read`, `scoreConfigs:CUD`, `scoreConfigs:read`, `scores:CUD`, `traces:delete` |
| MEMBER | `TableViewPresets:CUD`, `TableViewPresets:read`, `alerts:CUD`, `alerts:read`, `annotationQueueAssignments:read`, `annotationQueues:CUD`, `annotationQueues:read`, `apiKeys:read`, `automations:read`, `batchExports:create`, `batchExports:read`, `comments:CUD`, `comments:read`, `dashboards:CUD`, `dashboards:read`, `datasets:CUD`, `datasets:read`, `evalDefaultModel:CUD`, `evalDefaultModel:read`, `evalJobExecution:read`, `evaluationRule:CUD`, `evaluationRule:read`, `evaluator:CUD`, `evaluator:read`, `llmApiKeys:read`, `llmSchemas:CUD`, `llmSchemas:read`, `llmTools:CUD`, `llmTools:read`, `objects:bookmark`, `objects:publish`, `objects:tag`, `playground:execute`, `project:read`, `projectMembers:read`, `promptExperiments:CUD`, `promptExperiments:read`, `prompts:CUD`, `prompts:read`, `scoreConfigs:CUD`, `scoreConfigs:read`, `scores:CUD` |
| VIEWER | `TableViewPresets:read`, `alerts:read`, `annotationQueues:read`, `automations:read`, `comments:read`, `dashboards:read`, `datasets:read`, `evalDefaultModel:read`, `evalJobExecution:read`, `evaluationRule:read`, `evaluator:read`, `llmApiKeys:read`, `llmSchemas:read`, `llmTools:read`, `project:read`, `promptExperiments:read`, `prompts:read`, `scoreConfigs:read` |
| NONE | — |

<a id="reading-scopes"></a>
### How to read the scopes

Each scope is `resource:action`. `read` grants viewing; `CUD` (create, update, delete) grants changes. The project-level `Admin` role has every project scope of `Owner` except `project:delete`. A few practical consequences of the tables above:

| You want a user to be able to…                                                                                                       | Minimum role                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| View traces, dashboards, prompts, datasets, and evaluators                                                                           | `Viewer` on the project (`project:read`, `dashboards:read`, `prompts:read`, …)                         |
| Export data from the UI                                                                                                              | `Member` (`batchExports:create`, `batchExports:read`)                                                  |
| Set up a [Blob Storage export](../api-and-data-platform/features/export-to-blob-storage.md)                                          | `Admin` (`integrations:CRUD`)                                                                          |
| Create scores, datasets, prompts, or evaluators                                                                                      | `Member`                                                                                               |
| Create, update, or delete alerts, including their metrics, filters, and thresholds                                                   | `Member` (`alerts:CUD`)                                                                                |
| Attach existing alert automations in the same project to an alert                                                                    | `Member` (`alerts:CUD`, `automations:read`)                                                            |
| Create, update, or delete notification automations                                                                                   | `Admin` (`automations:CUD`)                                                                            |
| Create or delete project API keys, LLM connections, or integrations                                                                  | `Admin` (`apiKeys:CUD`, `llmApiKeys:create`, `integrations:CRUD`)                                      |
| Delete traces or a project                                                                                                           | `Admin` for traces (`traces:delete`); `Owner` for the project (`project:delete`)                       |
| View or manage organization LLM connections                                                                                          | Organization `Admin` (`organizationLlmApiKeys:read`, `organizationLlmApiKeys:CUD`)                     |
| View or manage [organization model definitions](../observability/features/token-and-cost-tracking.md#organization-model-definitions) | Organization `Admin` (`organizationModels:read`, `organizationModels:CUD`)                             |
| Create organization API keys, delete the organization, or manage billing                                                             | Organization `Owner` (`organization:CRUD_apiKeys`, `organization:delete`, `langfuseCloudBilling:CRUD`) |
| Call the [AI Gateway](../ai-gateway/overview.md) and create their own gateway keys                                                      | Organization `AI Gateway` or `Member` (`gateway:invoke`)                                               |
| See [AI Gateway analytics](../ai-gateway/features/analytics.md) of their own usage                                                      | Organization `AI Gateway` (`gateway:invoke`)                                                           |
| Set up the AI Gateway: provider credentials, models, ingestion mode, and service account keys                                        | Organization `Admin` (`gateway:manage`)                                                                |

A user's effective role in a project is their [project-level role](#project-level-roles) if one is assigned, otherwise their organization role. Assigning the project role `None` means "do not override the organization role" for that project. Projects in which the effective role lacks `project:read` are hidden from the user entirely, which is why a `Viewer` or `None` organization member may see `Forbidden` on project endpoints until a project role is granted. Roles of the user's groups add to this; see [How access combines](#effective-access).

A platform team with the Admin or Owner role can provision notification automations. Product teams with the Member role can then independently create alerts and attach those existing automations without Admin assistance. Members cannot create, edit, or delete the automations themselves. See [Alert permissions](../observability/features/alerts.md#permissions) for details.

## Managing users

### Add a new user to an organization

In the organization settings, you can add users via their email address and assign them a role. They will receive an email notification and will be able to access the organization once they log in. Users who do not have a Langfuse account yet, will be listed as pending invites until they sign up.

### Changing user roles

Any user with the `organizationMembers:CUD` permission can change the role of a user in the organization settings. This will affect the user's permissions across all projects in the organization. Users can only assign roles that are lower or equal to their own role.

## Managing Projects

### Add a new project

Any user with the `projects:create` permission can create a new project within a Langfuse organization.

### Transfer a project to another organization

Only users with the `projects:transfer_org` permission can transfer a project to another organization. This will remove the project from the current organization and add it to the new one. Access to the project will depend on the roles configured in the new organization.

During this process, no data will be lost, all project settings, data, and configurations will be transferred to the new organization. The project remains fully operational as API keys, settings (except for access management), and data will remain unchanged and associated with the project. All features (e.g. tracing, prompt management) will continue to work without any interruption.

<a id="project-level-roles"></a>
## Project-level roles

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Enterprise Edition |

Users by default inherit the role of the organization they are part of. For more fine-grained control, you can assign a user a role on the project level. This is useful when you want to differentiate permissions for different projects within the same organization.

If a project-level role is assigned, it will override the organization-level role for that project. Roles granted through groups still add to it; see [How access combines](#effective-access).

If you want to give a user access to only certain projects within an organization, you can set their role to `None` on the organization level and then assign them a role on the project level.

<a id="groups"></a>
## Groups

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Enterprise Edition |

Groups let you grant roles to a team instead of user by user. Every member of a group gets the organization role and the project roles the group grants.

<a id="create-groups"></a>
### Create groups

- **Synced from your identity provider:** your IdP pushes groups and their members through SCIM. The IdP owns the group's name and members, so they are read-only in Langfuse. See [Group Management via SCIM](scim-and-org-api.md#scim-groups).
- **Created in Langfuse:** in **Organization Settings** > **Groups**, create a group and add organization members to it.

<a id="group-roles"></a>
### Assign roles to a group

A new group grants no access until it has a role. Owners and Admins set a group's roles for both kinds of groups:

- **Organization Settings** > **Groups**: the organization role the group grants. It applies to all projects.
- **Project Settings** > **Groups**: the [project-level role](#project-level-roles) the group grants on that project. Project Admins can only grant a project role whose permissions they hold themselves.

A group can grant `Admin`, `Member`, or `Viewer`. Its organization role can also be `AI Gateway`.

<a id="effective-access"></a>
### How access combines

A user can get access to a project through their organization role, a [project-level role](#project-level-roles), and the roles of the [groups](#groups) they belong to. Langfuse resolves them per project:

1. **Direct role:** the user's project-level role on the project if one is assigned, otherwise their organization role.
2. **Group roles:** the organization role of every group the user is in, which applies to all projects, and each group's role on this project.
3. **Combined access:** the user has every permission that the direct role or any group role grants. Group roles only add access; no role removes a permission that another one grants.

Organization permissions, such as managing members or organization API keys, combine the same way: the user's organization role plus the organization roles of their groups.

In the table, Group A and Group B are example groups the user is a member of.

| Organization role | Project-level role | Group roles                                                        | Effective access on the project                                              |
| ----------------- | ------------------ | ------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| `Member`          | none               | none                                                               | `Member`                                                                     |
| `Admin`           | `Viewer`           | none                                                               | `Viewer`, because the project-level role overrides the organization role     |
| `None`            | none               | Group A: `Viewer` on the project                                   | `Viewer`                                                                     |
| `Viewer`          | none               | Group A: organization `Member`                                     | `Member`                                                                     |
| `None`            | `Viewer`           | Group A: `Admin` on the project                                    | `Admin`                                                                      |
| `None`            | none               | Group A: organization `Admin` and `Viewer` on the project          | `Admin`, because a group's project role does not lower its organization role |
| `None`            | none               | Group A: `Viewer` on the project; Group B: `Member` on the project | `Member`                                                                     |

**Example:** Maria's organization role is `None`, and she has the project-level role `Viewer` on the project _Chatbot_. She is also in the group `Data-Science`, which grants `Member` on _Chatbot_ and `Admin` on the project _Search_.

- On _Chatbot_, Maria is a `Member`. She holds both `Viewer` (her own role) and `Member` (from the group), and `Member` can do everything `Viewer` can and more.
- On _Search_, Maria is an `Admin`, from the group alone.
- On every other project, Maria has no access. Her organization role is `None`, and her group grants nothing there.
- If Maria is removed from `Data-Science`, she is back to `Viewer` on _Chatbot_ and loses access to _Search_.

To lower access that a group grants, remove the user from the group or change the group's role.

<a id="api-keys"></a>
## API keys

API keys authenticate calls to the [public API](../api-and-data-platform/features/public-api.md), the SDKs, and the [MCP server](../api-and-data-platform/features/mcp-server.md). They are not tied to a user:

- **Project API keys** (`pk-lf-…` / `sk-lf-…`) are scoped to one project and are created in **Project Settings → API Keys**. Managing them requires the `apiKeys:CUD` scope (`Owner` or `Admin` on the project); `Member` can see the list.
- **Organization API keys** are scoped to the whole organization and are created in **Organization Settings → API Keys**. They work with the [Organization Management API](scim-and-org-api.md), and with the SDKs, the public API, and the MCP server in every project of the organization. Managing them requires the `organization:CRUD_apiKeys` scope (organization `Owner`).

To pick the project, set its ID where the SDKs expect the public key, or send it in the `langfuse-project-id` header of [public API requests](../api-and-data-platform/features/public-api.md#authentication).

**The secret key is shown exactly once, when the key is created.** Langfuse stores only a one-way hash of the secret, so it cannot be displayed again or recovered by support. The settings page shows only the public key and a masked preview (`sk-lf-...1234`) of each secret. If you lose a secret key, create a new key and delete the old one; there is no separate "rotate" operation, and rotation is exactly that pair of steps. Deleting a key invalidates it immediately, so switch your application to the new key before deleting the old one. Optionally set an expiry date on a key and use the **Last used** column to find keys that are safe to remove.

<a id="api-key-permissions"></a>
### Project API key permissions

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Available |
| Core | Available |
| Pro | Available |
| Enterprise | Available |
| Self Hosted | Available |

Choose a set of permissions under **Permissions** when creating a project API key to limit what the key can do. Give each integration the narrowest set of permissions that covers its job:

| Permissions           | Access                                                         | Typical use                                                                |
| --------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Full access (default) | All read and write privileges within the project.              | Admin scripts that manage API keys, members, and project settings          |
| Developer             | Debug traces, build datasets and run experiments from the SDK. | Local or cloud coding harnesses building applications with Langfuse        |
| Viewer                | Read-only access to the project's data.                        | Reporting, exports, dashboards built on the public API                     |
| Application           | Send traces and fetch prompts and skills for your application. | Deployed applications traced via the SDKs or OpenTelemetry                 |
| Scores ingestion      | Submit scores only.                                            | [User feedback from a web app](../observability/features/user-feedback.md) |

Keys created before these permissions were available keep their existing access. A key's set of permissions cannot be changed after creation. Create a new key with a different set of permissions instead.

## Related Resources

- [SCIM & Organization API](scim-and-org-api.md) to programmatically manage users, roles, projects, and API keys
- [Group Management via SCIM](scim-and-org-api.md#scim-groups) to grant organization and project roles to identity provider groups
- [How to structure projects and environments](https://langfuse.com/faq/all/managing-different-environments) for production, staging, and development
