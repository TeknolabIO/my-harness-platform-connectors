# Meta Muse and Muse Code

Use the [shared listing and test account](../connector-directories.md). For staging, use `https://mcp.staging.my-harness.ai/setup`.

- [ ] [Muse Code](https://dev.meta.ai/docs/muse-code/extending) plus installed `muse plugins --help` and `muse mcp --help` establish local plugin and marketplace support. Install with `muse plugins install /tmp/mh-bundles/muse --scope project` in a trusted disposable project. Review the single HTTP capability, approve it and connect. Use the server name shown by `muse mcp list`. Check the loopback OAuth callback and run setup_schema.
- [ ] For [Muse bot intake](https://platform.muse.ai/docs), use the [Muse Connector Platform](https://platform.muse.ai/) form. Enter My Harness, audience (fleet operators), account and regional restrictions. Demonstrate a complete read-only report combining node updates and agent issues in one conversation.
- [ ] Verify TeknolabIO and signing authority, logo rights, security and support contacts, maintenance owner, privacy and terms. Complete data processing disclosures for access, storage, onward sharing, retention and deletion. Review developer terms.
- [ ] Supply the environment, MCP URL, OAuth endpoints and scopes from the shared fields. Confirm the portal callback against `https://agent.meta.ai/api/hatch/oauth/callback`. Use only the secure intake channel for credentials. Document each of the 12 tools (limit 200) as Read, with inputs, results, permissions, errors, limits and no writes. Verify tool discovery, access denial and revocation.
- [ ] Provide a maintained sample account and demo, with login instructions that require no interactive codes or developer intervention. Preserve access for ongoing QA. Track assessment, tool review and end-to-end testing in the portal.
