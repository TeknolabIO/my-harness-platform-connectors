# Submission checklists · paste fields

Do not submit from this repository until v1 production is live, `shared/environment.json` is set to `"production"`, `python3 check_live.py` and `python3 release.py` pass, and the owner approves. Never upload a staging ZIP. Never paste credentials into a portal field that is not the provider's secure review channel.

Official sources checked on 2 January 2027:

- Claude connector: https://claude.com/docs/connectors/building/submission
- Claude review criteria: https://claude.com/docs/connectors/building/review-criteria
- Claude plugin: https://claude.com/docs/plugins/submit
- OpenAI upload: https://developers.openai.com/plugins/deploy/submission
- OpenAI review: https://developers.openai.com/plugins/deploy/app-review
- OpenAI guidelines: https://developers.openai.com/apps-sdk/app-submission-guidelines/
- Grok Build plugins: https://docs.grok.com/build/agents-window/reference/plugins
- Cursor third-party catalog: https://github.com/cursor/plugins
- Muse connector: https://platform.muse.ai/docs
- Muse Code plugins: https://meta-models.github.io/muse-code-sdk/next/guides/plugins/
- Antigravity: https://antigravity.google/docs/build-plugins/

## Shared production values

| Field | Paste |
|---|---|
| Name / slug / version | My Harness / `my-harness` / 1.0.0 |
| Publisher | TeknolabIO |
| Website | https://my-harness.ai/ |
| Documentation | https://my-harness.ai/developers/#connectors |
| Support | https://my-harness.ai/developers/#connectors and hi@my-harness.ai |
| Privacy | https://my-harness.ai/privacy/ |
| Terms | https://my-harness.ai/terms/ |
| MCP URL | https://mcp.my-harness.ai/setup |
| Transport | Streamable HTTP |
| Auth | OAuth required, public client, DCR, PKCE S256, refresh |
| Authorization URL | https://mcp.my-harness.ai/oauth/authorize |
| Token URL | https://mcp.my-harness.ai/oauth/token |
| Registration URL | https://mcp.my-harness.ai/register |
| Scopes | `openid` `myharness/state.read` |
| Icon | square PNG, 1024 × 1024, from `shared/logo.png` |
| Category | Productivity |
| One-liner | Plan My Harness setup and check node updates, usage and agent issues. |
| Description | Get step-by-step setup instructions for cloud and on-premise deployments. Read fleet status and service usage from your workspace. |
| Prerequisite | A My Harness account. Review uses a sample workspace with demo-node, a pending update, usage and one open issue. |
| Repository | https://github.com/TeknolabIO/my-harness-platform-connectors |

## Claude connector

Portal: https://claude.ai/directory/manage → Submit new → MCP connector.

| Portal step | Paste |
|---|---|
| Connection | Universal URL `https://mcp.my-harness.ai/setup` |
| Authentication requirement | Always required |
| Authentication method | OAuth 2.0 with Dynamic Client Registration |
| Callback | `https://claude.ai/api/mcp/auth_callback` |
| Server name | My Harness |
| One-liner | Plan My Harness setup and check node updates, usage and agent issues. |
| Description | Get step-by-step setup instructions for cloud and on-premise deployments. Read fleet status and service usage from your workspace. A My Harness account is required. Tools are read-only. |
| Categories | Productivity |
| Documentation URL | https://my-harness.ai/developers/#connectors |
| Privacy policy URL | https://my-harness.ai/privacy/ |
| Support contact | hi@my-harness.ai |
| Icon | Upload `claude/.claude-plugin/icon.png` |
| Slug | `my-harness` (permanent after publication) |
| Use cases | Plan cloud or on-premise setup. Check node updates, usage and agent issues. |
| Account requirement | My Harness account |
| Reads or writes | Reads data |
| Company | TeknolabIO |
| Company website | https://my-harness.ai/ |
| Primary contact | hi@my-harness.ai |
| Data handling | First-party API. No personal health data. No sponsored content. |
| Allowed link URIs | Leave empty. The connector does not open external links. |
| Screenshots | Not required. This is not an MCP App. |

Test every tool as a custom connector before Test & launch. Keep credentials out of the portal.

## Claude Code plugin

Portal: https://claude.ai/directory/manage → Submit new → Plugin bundle.

| Field | Paste |
|---|---|
| Repository | TeknolabIO/my-harness-platform-connectors |
| Plugin path | `claude` |
| Branch or tag | `main` after the release commit is on main |
| Listing source | `claude/.claude-plugin/plugin.json` and `claude/README.md` |
| Data handling: personal data | Reads workspace identifiers and fleet status after OAuth. Does not store tool payloads. |
| Data handling: other services | Sends data only to the declared My Harness MCP server. |
| Data handling: retention | No connector copy of tool payloads. Account data lasts while the account exists. |
| Data handling: under 18 | Not intended for children under 13. |
| Contact email | hi@my-harness.ai |
| Update method | GitHub push webhook, or scheduled check |

The repository is already public. Publication still needs the production MCP server submitted as a connector.

## ChatGPT and Codex

Portal: https://platform.openai.com/plugins. Upload `chatgpt.zip` from `python3 release.py --out /tmp/mh-release` after production discovery.

| Field | Paste |
|---|---|
| ZIP | Production `chatgpt.zip` |
| MCP URL | https://mcp.my-harness.ai/setup |
| Auth type | oauth |
| Client mode | dcr |
| Authorization / token / registration | Shared production values above |
| Domain challenge | Serve the portal token as plain text at `https://mcp.my-harness.ai/.well-known/openai-apps-challenge` or an eligible parent host |
| Display name | My Harness |
| Short description | Setup plans and fleet status |
| Support URL | https://my-harness.ai/developers/#connectors |
| Privacy / terms / website | Shared production values |
| Release notes | 1.0.0 adds read-only setup guidance and fleet status. |
| Positive cases | Imported from `chatgpt/plugin.json` |
| Negative cases | Imported from `chatgpt/plugin.json` |
| Demo recording URL | Owner supplies a reviewer-accessible walkthrough URL |
| Reviewer login URL | https://my-harness.ai/app/ |
| Reviewer credentials | Secure dashboard field only |
| Countries | Owner selects availability. Leave the package unrestricted unless counsel decides otherwise. |

Callback gate: if the authorization server does not advertise RFC 9207 issuer identification, ChatGPT uses `https://chatgpt.com/connector/oauth/{callback_id}`. Copy the exact dashboard redirect into the allowlist before testing. Never register the template string.

## Grok Build, Grok Bot and Cursor

Two submissions, both after production and owner approval. Do not open the upstream PR from this task.

### Cursor / Grok marketplace third-party PR

Use `cursor-plugins/third_party/my-harness/`. Follow [connector-directories.md](../connector-directories.md#cursor-third-party-submission).

| Field | Paste |
|---|---|
| Plugin folder | `third_party/my-harness` |
| MCP URL | https://mcp.my-harness.ai/setup |
| License | MIT, this folder only |
| PR title | feat(third_party): add my-harness plugin |

### Publisher form

https://cursor.com/marketplace/publish and https://grok.com/marketplace/submit-a-plugin

| Field | Paste |
|---|---|
| Work email | Owner publisher mailbox |
| Organization | TeknolabIO |
| Organization handle | teknolabio |
| Repository or MCP URL | https://github.com/TeknolabIO/my-harness-platform-connectors |
| Hosted plugin path | `cursor-plugins/third_party/my-harness` |
| Logo URL | Public raw URL of the release logo after the approved commit |
| Website | https://my-harness.ai/ |
| What it does | Plan My Harness setup and check node updates, usage and agent issues. |
| List on | Grok Bot and Cursor. Grok listing is marked coming soon on the form. |
| How to test | Install the hosted plugin, sign in with the sample workspace, call `setup_schema`, then a workspace read with `myharness/state.read`. |

Grok Bot custom fallback: Connectors → New Connector → Custom, name My Harness, URL `https://mcp.my-harness.ai/setup`, OAuth DCR.

## Muse

Muse Code has no public catalog. Distribute the `muse/` package from this repository or a local marketplace. The Muse bot listing uses https://platform.muse.ai/.

| Field | Paste |
|---|---|
| Connector name | My Harness |
| Intended users | Fleet operators with a My Harness account |
| Tasks | Setup guidance and read-only fleet reports |
| Browser difference | Account-scoped node, usage and issue reads that public pages do not expose |
| Restrictions | Requires a My Harness account. No write tools. |
| MCP URL | https://mcp.my-harness.ai/setup |
| Environment | Production |
| Auth | OAuth DCR, scopes `openid` and `myharness/state.read` |
| Callback to confirm | https://agent.meta.ai/api/hatch/oauth/callback |
| Tool count | 12, all Read, none Sensitive write |
| Test account | Dedicated sample workspace, password only, maintained for the listing lifetime |
| Privacy / terms / support | Shared production values |

Do not put Meta, Facebook, Instagram, WhatsApp, Oculus or Muse in the connector name.

## Antigravity

Portal: partner intake https://forms.gle/2EX5RFYPoJe1UgxR9 after `agy plugin validate --strict`.

| Field | Paste |
|---|---|
| Company | TeknolabIO |
| Domain | https://my-harness.ai/ |
| Plugin name | my-harness |
| Display name | My Harness |
| Description | Plan cloud or on-premise setup for My Harness and check node updates, service usage and agent issues in your workspace with read-only access. |
| Source | https://github.com/TeknolabIO/my-harness-platform-connectors/tree/main/antigravity |
| MCP URL | https://mcp.my-harness.ai/setup |
| Callbacks | https://antigravity.google/oauth-callback and https://antigravity.google.com/oauth/callback |
| Support | hi@my-harness.ai |
| Technical contact | Owner supplies the named person and email |

## Readiness labels

| Label | Meaning |
|---|---|
| ready | Package and paste fields are in this repository. |
| blocked-on-production | Needs live production MCP, docs, privacy disclosures or discovery. |
| needs-human | Needs owner identity, portal access, reviewer account, video, callback capture or a legal decision. |
