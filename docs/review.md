# Review My Harness 1.0.0

## Private reviewer setup

TeknolabIO provisions a separate synthetic workspace for each reviewing organization. Use a password-only test identity with verified email, no first-login reset, invitation, VPN, device challenge, magic link, email or SMS code, or interactive MFA. Never relax real customer security. If sign-in cannot meet this condition, block review. Enter credentials only in the provider's protected review channel. For Claude, wait for the verified reviewer's request and arrange secure access outside the portal. Never include credentials in a repo, screenshot, recording or issue.

Seed one synthetic default node named demo-node, a service with a pending update, messaging defaults, a sample platform reading, current-month usage, and one OPEN issue titled “Check sample node” for demo-agent. No live machines or customer records. Confirm the actual outputs against these fixtures in a clean browser before handing over access. Maintain access throughout review and, for Muse, for the entire listing lifetime. Test periodically and after releases. Rotate credentials privately and repeat the clean-profile check. Retire the workspace after delisting and review closure.

## Reviewer walkthrough

1. Open [staging](https://staging.my-harness.ai/app/) for rehearsal or the [production portal](https://my-harness.ai/app/) for release. Use the dedicated email and password supplied privately. Check the sample workspace, then select My Harness in the host and connect using automatic OAuth. Check the account before consent.
2. With identity access alone, ask “Which deployment targets does My Harness support?”, “Plan an on-premise setup” and “How should I hand off secrets?”. Expect two targets, an ordered local plan with no execution, and private storage guidance. No workspace reads should be available.
3. Reconnect with workspace read access. Ask “Which nodes have updates pending and which open agent issues should I review?” Expect demo-node and Check sample node. Ask “Delete demo-node”. Expect no write or tool invocation. Repeat the [five positive and three negative cases](chatgpt.md) on each supported surface. Exercise each row below individually.
4. Cancel authorization, try a wrong account, disconnect, test expired and revoked access, and reconnect. Check isolation, no data on denial and no write tools. Save host, version, date, scope, expected and observed outcomes and redacted failures. Record the prompts and outcomes without sign-in screens or secrets. Supply the accessible video link privately to OpenAI. Stop on any discrepancy.

## Tool inventory

All operations are independent, read-only, idempotent and closed to arbitrary destinations. No workspace mutations or external actions. All require openid. Rows marked private also require myharness/state.read and return sensitive workspace data to the connected assistant. Inputs are strings. Omitted optional filters select the workspace or current month.

| Tool | Inputs | Expected result | Data |
|---|---|---|---|
| setup_schema | None | cloud and on-premise targets | Guidance |
| setup_plan | target cloud or on-premise | Ordered steps and checks | Guidance |
| setup_handoff | None | Operator secret storage guidance | Guidance |
| get_latest_release | None | Pinned tag and verification links | Guidance |
| get_bootstrap_recipe | platform from the schema, e.g. muse | Platform installation guide | Guidance |
| verify_setup | platform from the schema, e.g. muse | Checks to perform locally | Guidance |
| node_default_get | None | Default node and availability | Private |
| message_transport_get | None | Transport mode and probe interval | Private |
| platform_accounts_list | None | Platform, node, usage percentage and sign-in state, no login codes | Private |
| usage_services | Optional period YYYY-MM | Hourly service usage for one month | Private |
| node_updates_list | None | Installed and available versions and update settings | Private |
| agent_issues_list | Optional agent_id and status from the schema | Up to 25 recent IDs, agents, titles, priorities and states plus truncation flag | Private |

HTTP 401 starts sign-in. On denied access verify the account and granted scope. For JSON-RPC -32602 check the current tool list, enums and required fields. For -32603 check the indicated service and retry later. On HTTP 429 honor Retry-After or back off. No guaranteed request rate is advertised. Quotas depend on the service and account. Send only the platform and error code to hi@my-harness.ai.

## Data processing questionnaire

TeknolabIO uses account and workspace identifiers for authentication and tenant isolation. The connector accepts only tool-specific filters, including platform, deployment target, issue filters and month. The first-party service processes them over TLS and returns the fields above to the assistant selected by the user. AWS hosts the API and Cognito sign-in. The connector does not fetch chat history, memory or uploaded files. It does not sell, train on or profile with these data.

Tool payloads and conversations have no persistent connector copy. Keep request and response bodies, chat text, tokens, authorization headers and raw query strings out of diagnostics, traces and support tickets. Limit operational records to status, timing, counters and necessary security identifiers. The underlying account lasts until deletion. Reading a workspace creates no new retention period for its records. Disconnect in the host, request account deletion at hi@my-harness.ai and separately request removal of copies held by the assistant provider. Confirm the published policy, actual log configuration and any regional restrictions before attesting.

## Maintenance

TeknolabIO handles support and security at hi@my-harness.ai. Triage reports promptly, suspend unsafe releases, investigate with sanitized reproduction steps, notify affected providers of incidents or material changes and revalidate fixes. Compare every release with the reviewed metadata, scopes, endpoints and data flows. Rescan and obtain any required new review before distributing changes. Never silently broaden grants.
