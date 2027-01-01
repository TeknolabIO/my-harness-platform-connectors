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

```sh
curl -fsS https://mcp.staging.my-harness.ai/.well-known/oauth-authorization-server -o /tmp/mh-discovery.json
python3 build.py /tmp/mh-discovery.json /tmp/mh-bundles
./validate.sh
claude plugin validate /tmp/mh-bundles/claude --profile directory --strict
muse plugins validate /tmp/mh-bundles/muse --json
agy plugin validate /tmp/mh-bundles/antigravity --strict --json
```

See the [platform checklists](README.md).

## Local checks

- [x] Validate Claude Code and install from the root marketplace in a disposable profile.
- [x] Install the Codex fallback and verify the enabled MCP transport URL.
- [x] Validate the Cursor marketplace, Agent Plugins base schemas and xAI index and catalog.
- [x] Validate Muse Code and install from the marketplace inside muse/.
- [x] Validate Antigravity in strict mode and install the single server.
- [ ] Complete authenticated client tests, including Grok Build, and portal-only scans.
