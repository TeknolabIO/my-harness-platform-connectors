# My Harness

Plan cloud or on-premise setup and inspect your agent fleet. Requires a My Harness account.
Enable the plugin and choose Connect. Sign in to My Harness, check the account and approve
the requested read access. Ask “Which deployment targets does My Harness support?” or
“Show my node update status.” Setup guidance runs no commands. Workspace reads require
`myharness/state.read`. Never paste credentials into chat.

For manual setup choose Streamable HTTP, https://mcp.my-harness.ai/setup and automatic OAuth.
Remove the connector in the host to disconnect. If login fails, check that the callback
is supported and retry with the intended account. Contact hi@my-harness.ai with the
platform and error code only.

[Documentation](https://my-harness.ai/developers/#connectors) · [Privacy](https://my-harness.ai/privacy/) · [Terms](https://my-harness.ai/terms/)

For setup, ask for a plan and review the steps before acting. To check your fleet,
ask for recent agent issues. If no nodes appear, verify your workspace and read grant.

OAuth uses dynamic client registration and PKCE. The `openid` scope identifies
your signed-in account. The `myharness/state.read` scope permits workspace
reads. No API key, client secret, shell access or write permission is required.

Licensed under the TeknolabIO Proprietary Software License. See [LICENSE](LICENSE).

After adding the TeknolabIO marketplace, run `/plugin install my-harness@teknolabio`.
