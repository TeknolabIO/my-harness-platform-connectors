# My Harness directory handoff (#582)

**Test on staging. No submissions before v1 and owner approval.** MyHarness-CEO owns account access, browser review, visual QA and publication after the v1 release. Do not upload a staging ZIP, or put credentials in a bundle, comment or video.

## Shared listing fields

| Field | Value for release |
|---|---|
| Display name / slug / version | My Harness / `my-harness` / 1.0.0 |
| Publisher / website / support and review mailbox | TeknolabIO / https://my-harness.ai/ / hi@my-harness.ai |
| Category | Productivity (Development for Grok) |
| One-liner | Plan My Harness setup and check node updates, usage and agent issues. |
| Description | Get step-by-step setup instructions for cloud and on-premise deployments. Read fleet status and service usage from your workspace. |
| Prerequisite | A My Harness account. Use a sample workspace with nodes, usage and issues for review. |
| Documentation / privacy / terms | https://my-harness.ai/developers/#connectors · https://my-harness.ai/privacy/ · https://my-harness.ai/terms/ |
| Icon | `shared/logo.png`, square 1024 × 1024, from logo.svg. Check small-size rendering and publisher approval. |
| Connection | Streamable HTTP, fixed https://mcp.my-harness.ai/setup, OAuth required, public client, code + S256 PKCE, refresh, token auth `none` |
| Discovery | https://mcp.my-harness.ai/.well-known/oauth-protected-resource/setup and https://mcp.my-harness.ai/.well-known/oauth-authorization-server |
| OAuth fields | `authorizationUrl` https://mcp.my-harness.ai/oauth/authorize · `tokenUrl` https://mcp.my-harness.ai/oauth/token · `registrationUrl` https://mcp.my-harness.ai/register · `client.mode` dcr · scopes `openid myharness/state.read` |
| Fallback | Add the same /setup URL as a custom remote server with automatic OAuth. Do not use /mcp or a guest URL. |

Use the shared descriptions above. For portals with a Brazilian Portuguese locale, have the owner approve localized copy before publishing.

### Audit and builds

The existing HTTPS endpoint already returned a 401 resource challenge, authorization metadata, fixed public-client registration, tool titles and all four annotation flags. It exposed unavailable operations, omitted resource scopes, dropped the setup resource during consent and rejected bound access tokens. Discovery now uses same-origin endpoints, preserves the resource and checks a supplied audience at both boundaries. See [consent and loopback handling](https://github.com/TeknolabIO/my-harness/blob/staging/docs/mcp-oauth-consent.md). The existing public pages now cover installation, access, removal and assistant data sharing. Browser owner should review the wording, retention policy, localization and layout.

All listed tools read bounded data, have a human title, and have readOnlyHint and idempotentHint true, destructiveHint and openWorldHint false. Test each using the sample account.

- [ ] With openid, check setup_schema, setup_plan, setup_handoff, get_latest_release, get_bootstrap_recipe and verify_setup. These return instructions or metadata without executing commands.
- [ ] With the read grant also check node_default_get, message_transport_get, platform_accounts_list, usage_services, node_updates_list and agent_issues_list. Each reads the signed-in workspace. Check denial of node_default_clear and guest token reuse.
- [ ] Confirm cancel, account switching, reconnect, expiry and refresh. Registration maps approved redirects to one public client. An unknown callback requires an exact reviewed addition, never a wildcard. The fixed CLI return URL is internal to the service.

Run from the repository root with an empty output directory. The builder checks discovery against the selected environment and writes unpacked folders and ZIPs. For release only, after promotion and authorization, obtain the release discovery document and use `--site my-harness.ai` with a fresh output path. Inspect every URL before publishing.

Live checks follow `shared/environment.json`. Leave the stage at `staging` until production is live, then change only that value.

```sh
python3 check_live.py
python3 release.py --out /tmp/mh-release
./validate.sh
```

For a rehearsal build from the staging fixture:

```sh
python3 build.py shared/staging.json /tmp/mh-bundles
claude plugin validate /tmp/mh-bundles/claude --profile directory --strict
muse plugins validate /tmp/mh-bundles/muse --json
agy plugin validate /tmp/mh-bundles/antigravity --strict --json
```

See the [paste-ready submission checklists](docs/submission.md) and [acknowledgement text](docs/acknowledgements.md).

## Local checks

- [x] Validate Claude Code and install from the root marketplace in a disposable profile.
- [x] Install the Codex fallback and verify the enabled MCP transport URL.
- [x] Validate the Cursor marketplace, Agent Plugins base schemas and xAI index and catalog.
- [x] Validate Muse Code and install from the marketplace inside muse/.
- [x] Validate Antigravity in strict mode and install the single server.
- [ ] Complete authenticated client tests, including Grok Build, and portal-only scans.

## Cursor third-party submission

**Wait for v1 production and owner approval before either submission.** Use the [hosted package](cursor-plugins/third_party/my-harness/) for Grok Bot Connect apps and the Grok Build marketplace. Only this folder is MIT, matching [Cursor's examples](https://github.com/cursor/plugins/tree/main/third_party/plaud). The root marketplace and separate [Build and TUI packages](docs/grok.md) remain Apache-2.0.

- [ ] Confirm publisher rights to distribute the logo and folder under MIT. Check production discovery, exact approved OAuth callbacks, sign-in and reconnect in Build and Bot (desktop and mobile). List tools and call `setup_schema` with a review account. Verify a workspace read with the read grant.
- [ ] Check [upstream main](https://github.com/cursor/plugins) for an existing listing and changes to the [auto-merge rules](https://github.com/cursor/plugins#auto-merging-new-third-party-plugins). Review any changes to scripts, schemas, workflow and dependencies before refreshing the validation pin. Never run unreviewed upstream revisions in self-hosted CI.
- [ ] From the connectors root with Node 24, npm, Python 3 and Git, run the following after approval. The validator fetches the reviewed revision into a temporary clone and exports a binary patch only on success. It inserts the [entry](cursor-plugins/marketplace-entry.json) and [row](cursor-plugins/README-row.md) without rewriting existing entries.

```sh
set -e
work=$(mktemp -d)
./cursor-plugins/validate.sh "$work/my-harness.patch"
gh repo fork cursor/plugins --org TeknolabIO --clone=false
git clone git@github.com:TeknolabIO/plugins.git "$work/plugins"
cd "$work/plugins"
git remote add upstream https://github.com/cursor/plugins.git
git fetch upstream main
git switch -c feat/my-harness upstream/main
git apply --index "$work/my-harness.patch"
git diff --cached --check
git diff --cached --stat
git commit -m "feat(third_party): add my-harness plugin"
node scripts/check-new-plugin-pr.mjs upstream/main HEAD
gitleaks git --redact --log-opts="upstream/main..HEAD" .
git push -u origin feat/my-harness
```

- [ ] Confirm exactly six new files under `third_party/my-harness/`, one entry in `.cursor-plugin/marketplace.json` and one matching root README row. Keep scripts, skills, hooks and local commands out of this diff. Open a non-draft PR from `TeknolabIO:feat/my-harness` to `cursor/plugins:main` titled **feat(third_party): add my-harness plugin**. Use this body after confirming the results, following [#1614](https://github.com/cursor/plugins/pull/1614).

```markdown
## Summary
Add My Harness for deployment planning and read-only workspace queries.

## Details
| Plugin | Slug | MCP Server URL |
| --- | --- | --- |
| My Harness | my-harness | https://mcp.my-harness.ai/setup |

Hosted Streamable HTTP with server placement and OAuth (DCR and PKCE).
A My Harness account is required. No static credentials or local commands.

## Testing
- Validated plugin and marketplace schemas, upstream tests and generated trees.
- Passed the single-plugin diff check. The README and marketplace descriptions match.
- Verified production OAuth, tools/list and a read-only setup_schema call.
```

- [ ] Monitor **Validate plugins** and the latest trusted `plugin-review/tests` status on the current head. Only the upstream bot posts the review result after connecting, listing tools and making a read-only call. Each push needs a fresh scan and review. If closed, check main and batch PRs such as [#1603](https://github.com/cursor/plugins/pull/1603) before resubmitting. Verify both live catalogs after inclusion.
- [ ] In parallel after approval, MyHarness-CEO applies at [Cursor Marketplace publish](https://cursor.com/marketplace/publish) under the publisher account. Use the shared listing fields, public [connector repository](https://github.com/TeknolabIO/my-harness-platform-connectors), hosted plugin path, Integrations category and PR link where applicable. Record both outcomes on [#582](https://github.com/TeknolabIO/my-harness/issues/582).
