# SCIM & Organization-Key Scoped API Routes

**Where is this feature available?**

| Plan | Availability |
| --- | --- |
| Hobby | Not Available |
| Core | Not Available |
| Pro | Teams Add-on required |
| Enterprise | Available |
| Self Hosted | Enterprise Edition |

Via organization-scoped API keys, you can administer projects, users, and project/organization memberships (see [RBAC docs](access-control-rbac.md)).

Langfuse is open and meant to be extended via custom workflows and integrations.
You can use these endpoints to automate project and user management on your Langfuse organization.

This documentation covers organization management APIs and SCIM-compliant user and group provisioning endpoints. For identity provider setup, see [Identity provider setup](#scim-vendor-guides).

For an end-to-end platform setup and onboarding workflow, follow [Run Langfuse as an internal platform](https://langfuse.com/guides/run-langfuse-as-a-platform).

If you self-host Langfuse, you can use the [Instance Management API](https://langfuse.com/self-hosting/administration/instance-management-api) to administer organizations across an instance.

## Authentication

Authenticate with the secret key of an organization API key as a Bearer token.
Organization scoped API keys can be created via the [Instance Management API](https://langfuse.com/self-hosting/administration/instance-management-api) or in the Organization Settings within the Langfuse UI.
Clients that only send a bearer token, such as [Microsoft Entra ID](https://langfuse.com/faq/all/scim-entra-id), can send the secret key alone as `Authorization: Bearer sk-lf-...`.

Example:

```bash
curl -H "Authorization: Bearer sk-lf-..." \
  https://cloud.langfuse.com/api/public/projects/{projectId}/apiKeys
```

## Organization Management

All applicable endpoints are marked with `(requires organization-scoped API key)`.
Those include the following routes:

- `POST /api/public/projects`
- `PUT /api/public/projects/{projectId}`
- `DELETE /api/public/projects/{projectId}`
- `GET /api/public/projects/{projectId}/apiKeys`
- `POST /api/public/projects/{projectId}/apiKeys`
- `DELETE /api/public/projects/{projectId}/apiKeys/{apiKeyId}`
- `PUT /api/public/organizations/memberships`
- `GET /api/public/organizations/memberships`
- `PUT /api/public/projects/{projectId}/memberships`
- `DELETE /api/public/projects/{projectId}/memberships`

See [API Reference](https://api.reference.langfuse.com) for more details.

<a id="user-management-via-scim"></a>
## User Management via SCIM

In addition, we implement the following [SCIM](https://datatracker.ietf.org/doc/html/rfc7642) compliant endpoints.
Use `/api/public/scim` as the base URI for them.

To create a new user within Langfuse, you can use the SCIM-style endpoints and `POST /Users`.
This will create a new user if the email does not exist yet.
Then it will add the user to the organization with role `NONE` unless a `roles` attribute is provided.

To change a user's organization role later, send `PUT /Users/{id}` with `active: true` and the new role in `roles`, for example `"roles": ["ADMIN"]`, or a `PATCH /Users/{id}` that replaces `roles`.
Okta uses `PUT` (see [Update a user's role in Okta](https://langfuse.com/faq/all/scim-okta#update-roles)) and Entra ID uses `PATCH` (see [Map roles in Entra ID](https://langfuse.com/faq/all/scim-entra-id#map-roles)).

- Only the first value of `roles` is used.
- If `roles` is missing or empty, the user's current role is left unchanged. A periodic IdP sync that does not send roles therefore cannot downgrade anyone.
- Role values are case-sensitive. An unknown value, such as `admin`, is rejected with `400` when a user is created and ignored when a user is updated.
- Granting or removing `OWNER` requires an organization API key with full access. The last owner of an organization cannot be demoted or removed.
- SCIM sets the organization role only. Project-level roles are managed with the project membership endpoints (see above).
- `AI_GATEWAY` is a valid role. It can call the [AI Gateway](../ai-gateway/overview.md) and manage its own gateway keys, with no project access. See [organization roles](access-control-rbac.md).

  When SCIM deprovisions and re-provisions a user (e.g. during initial SCIM setup or IdP sync), the user's organization role may be overwritten with the role configured in the SCIM `roles` attribute (defaulting to `NONE`).
  To avoid accidental role downgrades, make sure the `roles` attribute in your IdP is set to the correct value - e.g. `OWNER` for organization owners - **before** enabling SCIM provisioning.

To remove a user from an organization, call the `DELETE /Users/{id}` endpoint, or send `active: false` with `PUT` or `PATCH`.
This will not delete the user itself, only its membership with the organization, together with the user's project roles, group memberships, and [gateway keys](../ai-gateway/features/authentication.md#key-types).
If the user is provisioned again, project roles and gateway keys are not restored.

SCIM provisioning does not set a password.
A `password` attribute in the request body is accepted for compatibility — Okta sends a placeholder value on every user create, even when password sync is disabled — but Langfuse ignores it, so provisioned users never receive a credential from SCIM.
Provisioned users sign in via Single Sign-On (SSO), or set their own password through the "Forgot password" flow, which confirms that they control the email address.

To authenticate provisioned users via SSO, you need to:

- Langfuse Cloud: configure an Enterprise SSO provider ([docs](https://langfuse.com/security/auth)).
- Self-hosted: configure `AUTH_<PROVIDER>_ALLOW_ACCOUNT_LINKING` for your SSO provider to ensure that the user accounts are linked correctly [SSO Docs](https://langfuse.com/self-hosting/security/authentication-and-sso#additional-configuration).

The following SCIM endpoints are available:

- `GET /ServiceProviderConfig`
- `GET /ResourceTypes`
- `GET /Schemas`
- `GET /Users`
- `POST /Users`
- `GET /Users/{id}`
- `PUT /Users/{id}` (provision, deprovision, or change the organization role)
- `PATCH /Users/{id}` (`add` and `replace` of `active` and `roles`, to provision, deprovision, or change the organization role; other attributes are ignored)
- `DELETE /Users/{id}`

<a id="scim-groups"></a>
## Group Management via SCIM

Your identity provider (IdP) can push its groups to Langfuse with the SCIM `/Groups` endpoints.
Langfuse keeps each group and its members in sync with the IdP, and you decide in Langfuse which organization or project role each group grants.
This lets you manage access by team (for example, "everyone in `Langfuse-Engineering` is a Member of the organization") instead of user by user. For how groups and roles work in general, see [Groups](access-control-rbac.md#groups).

<a id="scim-groups-how-it-works"></a>
### How groups work

- **SCIM syncs groups and members, not roles.** A group pushed by your IdP starts with no role and grants no access until a Langfuse admin assigns it one.
- **Members must be provisioned users.** A group can only contain users that are already members of the organization, provisioned via `/Users` or added manually. If a group references an unknown user, Langfuse rejects the request with `400` and the message `Members not found in organization: … Provision the users via /Users first.`
- **Roles are assigned in Langfuse.** Owners and Admins set the organization and project roles a group grants in the Langfuse UI; see [Assign roles to a group](access-control-rbac.md#group-roles).
- **Groups only add access.** A user's permissions combine their direct role with every role their groups grant, so a group can raise access but never lower it. See [How access combines](access-control-rbac.md#effective-access) for the rules and examples. To lower access, remove the user from the group in your IdP.
- **Membership changes apply immediately.** When your IdP adds or removes a member, the user gains or loses the access the group grants on the next request.
- **Renaming a group keeps its roles.** Langfuse updates the name; role assignments and members are unchanged.
- **Deleting a group removes the access it grants.** When your IdP deletes the group, or unlinks it with the option to delete it in the target app, Langfuse deletes the group and its role assignments. Users keep their organization membership and any direct role assignments.
- **Deprovisioning a user removes them from all groups.** When a user is deactivated or unassigned in the IdP, Langfuse removes their organization membership and, with it, their group memberships. If the user is provisioned again, the IdP's next group push restores their memberships.

Group changes made via SCIM are recorded in the [audit log](audit-logs.md), attributed to the organization API key used by your IdP.

<a id="scim-groups-endpoints"></a>
### Group endpoints

Use `/api/public/scim` as the base URI.

- `GET /Groups` (supports `filter=displayName eq "…"` and `filter=externalId eq "…"`, `startIndex`, `count` up to 100, and `excludedAttributes=members`)
- `POST /Groups`
- `GET /Groups/{id}`
- `PUT /Groups/{id}` (replace the display name and full member list)
- `PATCH /Groups/{id}` (`add`, `remove`, and `replace` of `members`, `displayName`, and `externalId`, including `remove` with a `members[value eq "…"]` filter)
- `DELETE /Groups/{id}`

`GET /ResourceTypes` and `GET /Schemas` list the `Group` resource, so IdPs that read them detect group support automatically.

<span id="okta" />
<span id="okta-update-roles" />
<span id="okta-push-groups" />
<span id="entra-id" />
<span id="entra-id-roles" />
<span id="entra-id-groups" />
<span id="entra-id-troubleshooting" />

<a id="scim-vendor-guides"></a>
## Identity provider setup

Follow a provider guide for step-by-step SCIM provisioning setup and troubleshooting:

- [Okta SCIM setup](https://langfuse.com/faq/all/scim-okta)
- [Microsoft Entra ID SCIM setup](https://langfuse.com/faq/all/scim-entra-id)
