# Claude apps and Claude Code

Use the [shared listing and test account](../connector-directories.md). For staging, use `https://mcp.staging.my-harness.ai/setup`.

- [ ] Paid account with directory rights. In [Manage](https://claude.ai/directory/manage), choose Submit new → MCP connector. Enter the fixed URL, required OAuth, automatic DCR and callback `https://claude.ai/api/mcp/auth_callback`. Sync tools and check titles and permissions.
- [ ] Enter shared fields, permanent slug, 1–5 categories, company, primary contact, account requirement and read-only use cases. Upload the icon. No embedded UI, carousel or external-link permissions requested.
- [ ] Declare first-party API, no sponsored content or health use case. Exercise every tool in Claude, confirm policy, API ownership, financial, media, injection, conversation data and documentation acknowledgements. Keep test credentials out of this portal.
- [ ] Pair the remote listing with the separate Claude Code plugin directory containing .claude-plugin/plugin.json, icon.png under .claude-plugin, .mcp.json, README and LICENSE. Test install, connect and remove. [Anthropic submission guide](https://claude.com/docs/connectors/building/submission).
- [ ] In a disposable profile, follow the [marketplace guide](https://code.claude.com/docs/en/plugin-marketplaces). Run `/plugin marketplace add /tmp/mh-bundles/claude-marketplace`, then `/plugin install my-harness@teknolabio`. Verify MCP connection and uninstall.
- [ ] For [Desktop and web](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities), add the remote URL through Customize → Connectors → Add custom connector. Complete OAuth, test workspace reads and disconnect. No local MCPB is needed.
- [ ] For [plugin submission](https://claude.com/docs/plugins/submit), use a separate approved GitHub distribution containing the built marketplace. Connect a GitHub account with push rights, select Plugin and supply repository, branch or tag and path `plugins/my-harness`. Validate, inspect permissions and choose an update method. Publication requires public source. Keep this packaging repository private.
