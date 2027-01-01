# My Harness

Plan a cloud or on-premises deployment and check your fleet through the [My Harness](https://my-harness.ai/) hosted MCP server.

## Install

1. Open **Cursor Settings → Plugins**, search for **My Harness** and click **Install**. In Grok Bot, select **My Harness** in **Connect apps** when listed.
2. Sign in with your My Harness account and review the OAuth consent screen. The connector uses dynamic client registration and PKCE. No API key is needed.
3. Ask “What information do I need to set up My Harness on premises?” Setup tools return instructions. You decide whether to run them.

## Workspace access

The server uses Streamable HTTP at `https://mcp.my-harness.ai/setup`. Sign-in uses `openid`. With `myharness/state.read`, you can ask “Which nodes have updates available?” or “Summarize open agent issues in my workspace.” Results are shared with the assistant. Disconnect the server in your client's connector settings to stop using it.

[Documentation](https://my-harness.ai/developers/#connectors) · [Privacy](https://my-harness.ai/privacy/) · [Terms](https://my-harness.ai/terms/) · [Support](mailto:hi@my-harness.ai)
