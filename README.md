# My Harness platform connectors

Private source for TeknolabIO's official marketplace plugins and directory
listings. Community connectors that users submit to their My Harness accounts
are outside this repository. [The service](https://github.com/TeknolabIO/my-harness)
owns OAuth, the remote MCP endpoint, tool permissions and public policy pages.

Start with the [shared listing fields and review tests](connector-directories.md).
Use each provider's checklist for both the coding client and the app.

| Platform | Generated package | App or bot |
|---|---|---|
| [Claude](claude/README.md) | Claude Code marketplace and directory plugin | Remote connector for Claude.ai and Desktop |
| [ChatGPT](chatgpt/README.md) | Portable directory ZIP and Codex compatibility marketplace | Shared ChatGPT and Codex listing |
| [Grok](grok/README.md) | Build Agents Window package and separate TUI catalog | Custom connector |
| [Muse](muse/README.md) | Muse Code local plugin | Muse Connector Platform intake |
| [Antigravity](antigravity/README.md) | Native agy and App plugin | Check Remote Agents eligibility |

## Build and check

Run from this directory. The fixture models staging discovery for offline
tests. Use a fresh discovery response for an environment check.

```sh
python3 build.py shared/staging.json dist
./validate.sh
```

The builder writes five ZIPs and their extracted roots, two local marketplace
trees and Grok's catalog files. Only the files inside the selected artifact
belong in a provider distribution. Source folders are templates. Checklists,
the fixture and credentials do not belong in packages.

CI uses only self-hosted macOS runners. Install Python 3.10+, uv, jq, curl,
shasum, Claude Code, Muse Code, agy and Codex CLI (or the ChatGPT Mac app).
Validation fails if a CLI is missing. It uses a temporary Codex profile,
downloads checksum-pinned xAI tools and Agent Plugins schemas, and checks
the generated catalog index. To refresh the index, run xAI's generator in
a built catalog with its scripts directory and copy the result to
`grok/plugin-index.json`. Review upstream changes before updating checksums.

Keep this repository private. Distribution requires owner approval of the
artifact, rights, account and release endpoints. The inherited proprietary
license does not grant public redistribution. CI never submits or publishes.
