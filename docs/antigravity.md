# Google Antigravity CLI and bot

Use the [shared listing and test account](../connector-directories.md). For staging, use `https://mcp.staging.my-harness.ai/setup`.

- [ ] [Build and distribute](https://antigravity.google/docs/build-plugins/) via the Marketplace partner intake linked there. Use the [plugin subdirectory](https://github.com/TeknolabIO/my-harness-platform-connectors/tree/main/antigravity) at the reviewed release revision. Check plugin.json fields name, displayName, version, description, author, logo, suggestedPrompts, plus README, LICENSE and mcp_config.json with serverUrl. Test `agy plugin install /tmp/mh-bundles/antigravity` in a disposable profile.
- [ ] Test the [App and Remote Agents](https://antigravity.google/docs/plugins/) through Marketplace in a new conversation. Confirm eligibility and account policy. A local install does not carry over. Use [custom HTTP setup](https://antigravity.google/docs/mcp/) where supported. Use the same URL, automatic OAuth and both callbacks `https://antigravity.google/oauth-callback` and `https://antigravity.google.com/oauth/callback`. Verify consent and a read from each. No independent bot listing assumed.
