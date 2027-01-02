# Directory compliance · v1 · 2 January 2027

Scope is the public My Harness packages and their **directory OAuth client on /setup**. Operator sessions, managed keys, the local CLI and other services are outside these grants. The connector repository uses Apache-2.0 except for the [MIT Cursor submission](../cursor-plugins/third_party/my-harness/LICENSE). The product license is unchanged.

**Met** means implemented with the evidence shown. **Staging** means a public check against staging. **Prepared** means materials exist and a live exercise is outstanding. **Owner** requires provider access, organizational evidence or an authorized decision. **Release** requires v1 infrastructure or a release revision. None denotes provider approval. Shared rows apply independently to all five families.

## Shared controls

| Requirement | Evidence | Status |
|---|---|---|
| First-party fixed HTTPS service | [Listing](../connector-directories.md), [host configuration][infra], build.py rejects cross-host discovery | Met |
| Authenticate before any tool | [401 challenge][resource], check_live.py checks WWW-Authenticate and exact resource | Staging |
| Public dynamic registration without client secret | [Registration][dcr], check_live.py tests eight callbacks and a rejected foreign redirect | Staging |
| Code flow with S256 and refresh | [Discovery][auth], TestConsentContextValid and TestConsentContextRejections in cmd/mcplambda | Met |
| Least privilege and account isolation | [Grant filter][scope] and [TestHostedSetup][wire] verify six identity tools, six additional workspace reads, rejected wrong audience and write | Met |
| Separate named reads, no generic HTTP or command tool | [Inventory](review.md#tool-inventory), [dispatch][dispatch] checks the same grant before invoking | Met |
| Every tool has a title and explicit readOnlyHint, destructiveHint, idempotentHint and openWorldHint | [Wire test][wire] expects true, false, true, false respectively | Met |
| Short unique names and plain descriptions without behavioral instructions, tool chaining, external instructions or hidden encodings | [TestHostedSetup][wire] pins exact reviewed names, titles and descriptions and checks length and uniqueness | Met |
| No transfers of money, cryptocurrency or other assets | Exhaustive [read allowlist][scope] has no payment, trading or transaction operation | Met |
| No model-generated image, video or audio | [Inventory](review.md#tool-inventory) has no model or media generation call | Met |
| Only operation-specific inputs, no history, memory or file access | [Strict dispatch][dispatch], TestDirectoryIssues rejects unrelated fields and malformed filters | Met |
| Minimize sensitive results | [Projection tests][privacytests] exclude device codes, URLs, raw errors and issue bodies and cap issues at 25. [Direct API][api] and MCP share the field lists | Met |
| No conversation or tool payload storage, profiling or logging | [HTTP adapter][adapter], [handler][handler], [dispatcher][dispatch] and [logging rules](review.md#data-processing-questionnaire). [TestCorrelation][logs] checks sanitized failure logging | Met |
| Retention, sharing, deletion, disconnection and contact | Staging [privacy](https://staging.my-harness.ai/privacy/) covers assistant sharing. Production [privacy](https://my-harness.ai/privacy/) and [terms](https://my-harness.ai/terms/) are live and still omit connector disclosures | Release |
| Public setup guide, use cases and troubleshooting in English, pt-BR and Spanish | Staging [connector section](https://staging.my-harness.ai/developers/#connectors) is live. Production `/developers/` returned 404 on 2 January 2027 | Release |
| Invalid parameters and service failures | [Validation and RPC errors][dispatch], [reviewer recovery steps](review.md#tool-inventory) | Met |
| Dedicated reviewer identity and realistic data, no interactive codes | [Account plan](review.md#private-reviewer-setup). Provision and privately verify access per platform | Prepared |
| Consent, cancellation, expiry, revocation and client QA | [Staging scenario][e2e] calls every tool. [Walkthrough](review.md#reviewer-walkthrough). Record results on each actual host | Prepared |
| Domain, API, brand rights and accountable publisher | [Listing fields](../connector-directories.md). Confirm organization authority and logo rights | Owner |
| Incident handling, maintenance and change review | [Maintenance](review.md#maintenance) and hi@my-harness.ai | Met |
| Public documentation live by publication | Publish the landing assets separately at v1. Production `/developers/` returned 404 on 2 January 2027. After the pages are live, set `shared/environment.json` to production and run `python3 check_live.py` | Release |
| Release availability and package parity | [Release gate](../README.md#release-gate) checks live discovery and rebuilds bundles | Release |

## Claude Directory and Claude Code

Sources include the [checklist](https://claude.com/docs/connectors/building/review-criteria), [submission](https://claude.com/docs/connectors/building/submission), [authentication](https://claude.com/docs/connectors/building/authentication), [terms](https://support.claude.com/en/articles/13145338) and [policy](https://support.claude.com/en/articles/13145358).

| Requirement | Evidence | Status |
|---|---|---|
| MCP developer guidelines | Shared controls above, [Claude procedure](claude.md). Complete the client tests before acknowledging | Prepared |
| No financial transfers | [Fixed reads][scope] | Met |
| No AI media generation | [Fixed reads][scope] | Met |
| No prompt injection or encoded instructions in tool descriptions | [Exact metadata checks][wire] | Met |
| No extraneous conversation collection | [Handler][handler] and [input checks][dispatch] | Met |
| Documentation by publication | [Public guide](https://my-harness.ai/developers/#connectors), production gate above | Release |
| Fixed server, OAuth required and public DCR | [Callback][infra] and check_live.py | Staging |
| Every title and permission hint | [Wire contract][wire] | Met |
| At least three working examples and bounded first-party tools | [Review scenarios](review.md#reviewer-walkthrough) and [inventory](review.md#tool-inventory) | Prepared |
| No sponsored content, regulated advice or UI link grants | [Listing](../connector-directories.md) and claude/.mcp.json | Met |
| Strict plugin packaging and install | validate.sh runs Claude marketplace and directory validation and isolated install | Met |
| Test every tool with Inspector and custom Claude connection | [Claude steps](claude.md), record web and Desktop results. No credentials in portal | Prepared |
| Directory rights, terms, policy, review contacts and change notices | [Claude steps](claude.md) and [maintenance](review.md#maintenance). Confirm permanent slug and GitHub publisher rights | Owner |

## OpenAI ChatGPT apps and Codex plugins

The [plugin guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines/) cover both surfaces. See also [usage policies](https://openai.com/policies/usage-policies/), [review](https://developers.openai.com/plugins/deploy/app-review), [submission](https://developers.openai.com/plugins/deploy/submission), [OAuth](https://developers.openai.com/plugins/build/auth) and [Codex packaging](https://developers.openai.com/codex/plugins/build).

| Requirement | Evidence | Status |
|---|---|---|
| Useful original purpose, accurate prompts and publisher | [Portable manifest](../chatgpt/plugin.json) and [test cases](chatgpt.md) | Met |
| Safe audience, user intent, no manipulation, ads, checkout or regulated actions | [Fixed reads][scope] and [negative scenarios](chatgpt.md). No widgets, skills or iframe | Met |
| Privacy policy, necessary inputs, no credential fields or broad profile capture | [Privacy](https://staging.my-harness.ai/privacy/), [projection tests][privacytests], [inventory](review.md#tool-inventory) | Met |
| Independent tools with explicit safety annotations | [Wire contract][wire] and [grant checks][scope] | Met |
| Protected remote server with explicit OAuth fields, no static headers | [MCP config](../chatgpt/mcp.json) and test_build.py test_staging | Met |
| Codex compatibility installation and discovery | [Fallback](../codex/.codex-plugin/plugin.json), validate.sh checks installed URL | Met |
| Verified identity, project and Apps Management Write | [Portal steps](chatgpt.md) | Owner |
| Domain proof on eligible origin | [Exact plain-text challenge instructions](chatgpt.md#domain-proof). Portal value required | Owner |
| Actual ChatGPT redirect | [Callback gate](chatgpt.md). Only the stable redirect is preconfigured. Check portal URL and add any assigned callback exactly before QA | Owner |
| Portal ZIP, permission justifications, tool scan and findings | [Upload checklist](chatgpt.md), [scope rationale](review.md#tool-inventory). Generic schema check excludes the OpenAI auth extension | Owner |
| No-code login and maintained sample workspace | [Provisioning](review.md#private-reviewer-setup) | Prepared |
| Five positive and three negative cases | [Cases](chatgpt.md). Run in ChatGPT desktop and mobile and Codex | Prepared |
| Walkthrough URL and release notes | [Walkthrough](review.md#reviewer-walkthrough), [version notes](chatgpt.md). Recording outstanding | Prepared |
| Attestations, approved countries, translations, publication and ongoing rescans | [Dashboard](https://platform.openai.com/plugins) and [change process](review.md#maintenance) | Owner |

## Grok Build Agents Window, TUI and Bot

Sources include [marketplace security](https://docs.grok.com/build/agents-window/help/security-and-privacy/marketplace-security), the [xAI PR template](https://github.com/xai-org/plugin-marketplace/blob/main/.github/PULL_REQUEST_TEMPLATE.md), [catalog rules](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md) and [Bot MCP](https://docs.grok.com/grok-bot/mcp).

| Requirement | Evidence | Status |
|---|---|---|
| Public open source and stated license | [Apache-2.0](../LICENSE), test_build.py test_committed_packages verifies each plugin manifest and bundled license | Met |
| Agents Window manifest and catalog | [Native manifest](../grok/.cursor-plugin/plugin.json), validate.sh runs pinned Cursor checks | Met |
| No hooks, installers, secret scraping, postinstall or remote execution | [TUI package](../grok-tui), [Agents Window package](../grok), test_committed_packages checks file sets | Met |
| Endpoint inventory and purpose | [Security disclosure](grok.md) and [service URLs](../connector-directories.md) | Met |
| Credentials and minimum permissions justified | [Scope rationale](grok.md) and [DCR][dcr] | Met |
| Single entry, homepage, description and generated index | [Catalog](../.grok-plugin/marketplace.json), validate.sh runs xAI generation check and catalog validation | Met |
| Remote source pinned to public 40-character commit | [Pin generator](../grok-entry.sh). Select reviewed tag and regenerate in upstream catalog at release | Release |
| Official ownership, distribution rights and manual initial and update reviews | [Template responses](grok.md). No external PR authorized | Owner |
| Security reports, remediation and withdrawal | [Maintenance](review.md#maintenance) | Met |
| Bot custom connection and host-specific consent | [Bot procedure](grok.md). Confirm actual redirect. No separate public Bot intake established | Prepared |

## Meta Muse Code and Muse connector

[Public guidelines](https://platform.muse.ai/docs) and [Muse Code](https://dev.meta.ai/docs/muse-code/extending) were accessible. [Platform terms](https://platform.muse.ai/terms) and [policies](https://platform.muse.ai/policies) required sign-in. Their private requirements have not been verified.

| Requirement | Evidence | Status |
|---|---|---|
| Audience, workflow, account prerequisites and supported regions | [Listing](../connector-directories.md), [combined report](review.md#reviewer-walkthrough). Confirm availability restrictions | Prepared |
| Business verification, binding authority, IP rights and responsible developer | [Intake](muse.md). Provide official documents and named contact | Owner |
| Developer terms and platform policies | Signed-in review of both links above before accepting | Owner |
| Privacy, product terms, support and security | [Public pages](../connector-directories.md), [maintenance](review.md#maintenance) | Met |
| Data processing questionnaire | [Purpose, protections, recipients, retention and deletion](review.md#data-processing-questionnaire). Reconcile portal answers | Prepared |
| Read classification, input, output, sensitivity, limits, errors, no side effects and tool count | [12 of 200 tools](review.md#tool-inventory), [wire test][wire] | Met |
| Transparent permissions, no transactions and approval scope | [Grant checks][scope] and [consent](muse.md) | Met |
| Environment, connector endpoints, permissions and callback | [Configuration](../muse/mcp.json) and check_live.py | Staging |
| Muse Code installation | validate.sh validates and installs from muse/.agents/plugins/marketplace.json | Met |
| Maintained test identity without codes or intervention for lifetime of listing | [Account plan](review.md#private-reviewer-setup). No account claimed | Prepared |
| Risk assessment, annotation, tool review and end-to-end QA | [Portal procedure](muse.md). Confirm actual callback, read results and revocation | Owner |

## Google Antigravity

See [build and distribution requirements](https://antigravity.google/docs/build-plugins/), [partner interest form](https://forms.gle/2EX5RFYPoJe1UgxR9) and [App and Remote Agents](https://antigravity.google/docs/plugins/).

| Requirement | Evidence | Status |
|---|---|---|
| Complete manifest, author, version, prompts, square logo and README | [Package](../antigravity), validate.sh runs strict agy validation and install | Met |
| Remote server URL and no plaintext secret | [Config](../antigravity/mcp_config.json) | Met |
| App and remote OAuth callbacks | check_live.py tests both Google redirects | Staging |
| Company, domain, technical contact and public support | [Intake worksheet](antigravity.md#partner-intake-worksheet). Named contact must confirm identity | Owner |
| Plugin description and documentation | [Listing fields](../connector-directories.md) | Met |
| No unscoped prompt, reasoning or output export | [Only declared server](../antigravity/mcp_config.json), [request handling][dispatch] | Met |
| No remote overrides of local instructions | [Declarative package](../antigravity) has no instruction files or hooks | Met |
| No hidden changes, installation or silent approvals | [Package contents test](../test_build.py) and [read-only grants][scope] | Met |
| Eligibility, authority to bind company and partner commitments | [Official intake](https://forms.gle/2EX5RFYPoJe1UgxR9) | Owner |
| App and Remote Agents end-to-end access | [Client checklist](antigravity.md). Local install alone does not establish marketplace access | Prepared |

[infra]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/infra/myharnessstack/setup_mcp.go#L5-L30
[scope]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/setupguide/mcp.go#L165-L189
[wire]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/cmd/mcplambda/main_test.go#L344-L405
[dispatch]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/setupguide/mcp.go#L410-L689
[adapter]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/mcphttp/apigw/apigw.go#L28-L41
[handler]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/mcphttp/handler.go#L149
[dcr]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/cmd/mcplambda/setup.go#L87
[privacytests]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/setupguide/directory_test.go
[pages]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/scripts/check-connector-pages.sh
[resource]: https://mcp.staging.my-harness.ai/.well-known/oauth-protected-resource/setup
[auth]: https://mcp.staging.my-harness.ai/.well-known/oauth-authorization-server
[logs]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/errorid/errorid_test.go#L13-L48
[api]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/internal/controlapi/api.go#L494-L523
[e2e]: https://github.com/TeknolabIO/my-harness/blob/871977f22dbe4f201f048c75d1b0248195cab4fb/scripts/staging-e2e/scenarios/23-oauth-consent.mjs#L249-L298
