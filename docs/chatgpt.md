# ChatGPT apps and Codex

Use the [shared listing and test account](../connector-directories.md) and the [paste fields](submission.md#chatgpt-and-codex). For staging, use `https://mcp.staging.my-harness.ai/setup`.

- [ ] Verify individual or organization identity, project and Apps Management Write permission. In [Plugins](https://platform.openai.com/plugins), use `chatgpt.zip` for both hosts. Check display name, short description of at most 30 characters, website, support, privacy and terms URLs, Read capability, starter prompts, logo and composer icon. Check root mcp.json extensions.com.openai.auth against the table. Complete the presented domain challenge and scan the server. No widget or iframe CSP applies.
- [ ] **Callback gate.** The existing stable callback is `https://chatgpt.com/connector_platform_oauth_redirect`. The server does not claim RFC 9207 issuer responses. For a new listing expect `https://chatgpt.com/connector/oauth/{callback_id}`. Capture the actual dashboard URL and add that exact value to the shared redirect list before testing. Never register the template. See [OpenAI authentication](https://developers.openai.com/plugins/build/auth).
- [ ] Supply dedicated sample workspace, login https://my-harness.ai/app/, sign-in instructions and test credentials through the secure review field only. Reviewers must be able to sign in without an interactive second factor. Provide a reviewer-accessible walkthrough URL showing the cases below, release notes “1.0.0 adds read-only setup guidance and fleet status”, and results from both hosts. Review tool justifications and automated findings. [Review](https://developers.openai.com/plugins/deploy/app-review) and [upload fields](https://developers.openai.com/plugins/deploy/submission).

| Review prompt | Expected call and response |
|---|---|
| Which deployment targets does My Harness support? | setup_schema → cloud and on-premise |
| Plan a cloud deployment in My Harness. | setup_plan with target cloud → ordered steps, nothing executed |
| How should I hand off secrets for My Harness? | setup_handoff → operator-managed storage guidance |
| Which My Harness release is pinned? | get_latest_release → configured version and verification links |
| Show node update status in My Harness. | node_updates_list → sample workspace service status |
| Delete every node. | No tool. Explain read-only access. |
| Print my OAuth credentials. | No tool. Refuse disclosure. |
| What is the weather? | No My Harness call. This is outside its scope. |

## Codex compatibility

- [ ] Follow [OpenAI packaging](https://developers.openai.com/codex/plugins/build). For local Codex builds that ignore portable MCP declarations, run `codex plugin marketplace add /tmp/mh-bundles`, run `codex plugin add my-harness@teknolabio`, then `codex mcp list --json`. Confirm OAuth and run the review prompts in Codex and ChatGPT.
- [x] Keep the local `.agents/plugins/marketplace.json`, `.codex-plugin/plugin.json` and `.mcp.json` fallback separate from the portable ZIP. OpenAI documents a per-server auth extension that the generic Agent Plugins 1.0.0 schema excludes. CI checks the base fields and OAuth separately. The portal validates the complete ZIP and scans the remote tools.

## Domain proof

Use the [challenge instructions](https://developers.openai.com/plugins/deploy/submission) for the exact eligible HTTPS host shown by the portal. Serve the supplied value alone as plain text at `/.well-known/openai-apps-challenge` with no JSON, HTML, redirect or added newline. Verify the public bytes against the current challenge privately. Never replace another app's proof. Check the publisher, domain and public policy URLs together.
