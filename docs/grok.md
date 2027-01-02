# Grok Build and Grok Bot

Use the [shared listing and test account](../connector-directories.md) and the [paste fields](submission.md#grok-build-grok-bot-and-cursor). For staging, use `https://mcp.staging.my-harness.ai/setup`.

For the shared hosted listing, follow the [Cursor third-party submission checklist](../connector-directories.md#cursor-third-party-submission). Only the upstream plugin folder uses MIT. The local Build and TUI packages below remain Apache-2.0.

## Build packages

- [x] Validate the [Agents Window](https://docs.grok.com/build/agents-window/plugins) catalog and native manifest with Cursor's validator. The [manifest reference](https://docs.grok.com/build/agents-window/reference/plugins) covers both formats. The portable manifest uses a logo extension because the base schema rejects a top-level logo. Cursor reads the native relative logo. Both use one mcp.json.
- [x] Validate the [TUI catalog](https://github.com/xai-org/plugin-marketplace), generated index and remote entry shape. The TUI loads grok-tui/.grok-plugin/plugin.json and .mcp.json.
- [x] Staging registration returned HTTP 201 for both Build redirects on January 1, 2027. Browser consent remains untested.
- [ ] After v1 approval, use the public repository URL at [Marketplace publish](https://cursor.com/marketplace/publish).
- [ ] For a future authorized TUI PR, run `./grok-entry.sh <release-tag>` and append that single entry to upstream .grok-plugin/marketplace.json. Verify the 40-character commit is public. In the upstream checkout run `python3 scripts/generate-plugin-index.py`, repeat with `--check`, then run `python3 scripts/validate-catalog.py`. Follow [contribution instructions](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md).
- [ ] Disclose Streamable HTTP at `https://mcp.my-harness.ai/setup`, DCR at `/register`, consent at `/oauth/authorize` and token exchange at `/oauth/token` on the same host. A My Harness account supplies identity through `openid` and fleet reads through `myharness/state.read`. No static secret or write access. License is Apache-2.0.

- [ ] Test the portable package under `~/.cursor/plugins/local/my-harness` in an isolated profile. Agents Window requires open source and manual review through the Marketplace publish link in its plugin guide. The public plugin source is Apache-2.0.
- [ ] Test [Build callbacks](https://docs.grok.com/build/agents-window/mcp) `https://www.cursor.com/agents/mcp/oauth/callback` and `http://localhost:8787/callback`. For [Grok Bot](https://docs.grok.com/grok-bot/mcp) use [Connectors](https://grok.com/connectors) → New Connector → Custom, shared name, URL and OAuth DCR. In [Bot](https://docs.grok.com/grok-bot/how-grok-bot-works), ask it to connect the My Harness MCP server if missing from its catalog. Confirm the actual bot redirect, connect and run setup_schema. [Custom flow](https://docs.grok.com/grok/connectors). No separate public bot submission form verified.

## Security disclosure for the [xAI template](https://github.com/xai-org/plugin-marketplace/blob/main/.github/PULL_REQUEST_TEMPLATE.md)

My Harness is a remote plugin distributed from TeknolabIO/my-harness-platform-connectors, path grok-tui, homepage https://my-harness.ai/developers/#connectors. The release owner must verify distribution rights and the public pin. The Apache-2.0 package is declarative. No scripts, hooks, skills, postinstall, environment reads or remote code execution. The MCP client calls the setup, registration, consent and token routes above for authenticated read access. Discovery uses the protected resource and authorization server metadata on that same host. Cognito handles browser sign-in. No plugin access to local files, credentials or arbitrary network targets. Installation instructions returned by the service are informational.
