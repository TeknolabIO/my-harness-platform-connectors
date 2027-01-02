# My Harness platform connectors

Ask “Which deployment targets does My Harness support?” or “Show my node update status.”
Connect your My Harness account using automatic OAuth at `https://mcp.my-harness.ai/setup`
(Streamable HTTP). Approve `openid` for identity and `myharness/state.read` for
read-only workspace access. Never paste credentials into chat.

This public repository contains production packages for v1. The [Apache-2.0 license](LICENSE) covers the connectors except the [MIT-licensed Cursor submission](cursor-plugins/third_party/my-harness/LICENSE). The hosted product retains its own terms. See the [compliance matrix](docs/compliance.md) for release gates.

## Install from a checkout

Use the repository root for the commands below. For staging, run them inside
the generated staging directory instead. Install only one variant per client.

| Platform | Package and local use | Review guide |
|---|---|---|
| Claude Code | Run `/plugin marketplace add .` then `/plugin install my-harness@teknolabio`. The catalog points to [claude](claude/). | [Claude apps and Code](docs/claude.md) |
| ChatGPT and Codex | [chatgpt](chatgpt/) is the portable ZIP root. For Codex compatibility run `codex plugin marketplace add "$PWD"` then `codex plugin add my-harness@teknolabio` to install [codex](codex/). | [OpenAI](docs/chatgpt.md) |
| Grok Build | The Cursor marketplace loads [grok](grok/). Copy that directory to `~/.cursor/plugins/local/my-harness` in a test profile. The TUI catalog uses [grok-tui](grok-tui/). | [Grok Build and Bot](docs/grok.md) |
| Muse Code | Run `muse plugins marketplace add teknolabio "$PWD/muse"` then `muse plugins install my-harness@teknolabio`. Use [muse](muse/) explicitly because root discovery selects Codex. | [Muse and bot](docs/muse.md) |
| Antigravity | Run `agy plugin install "$PWD/antigravity"` and sign in from the [plugin](antigravity/) settings. | [Antigravity](docs/antigravity.md) |

## Build and verify

Edit `templates/`, `shared/` or `build.py`. Each build needs an empty output
directory. The two JSON fixtures model expected endpoints for offline tests.
Only production builds can refresh tracked files. ZIPs stay in the output directory.

Live checks and the release rebuild read one file: `shared/environment.json`.
Leave `"stage": "staging"` until production MCP and docs are live. Then change
only that value to `"production"` and run the release command below.

```sh
python3 check_live.py
work=$(mktemp -d)
python3 build.py shared/production.json "$work/production" --site my-harness.ai --sync
python3 build.py shared/staging.json "$work/staging"
./validate.sh
```

CI compares the committed files byte for byte, validates both environments with
Claude, Muse and agy, and installs those plugins and Codex into disposable profiles.
It checks Cursor manifests, xAI catalogs and index, portable schemas and OpenAI
auth fields. Use a self-hosted Mac with Python 3.10+, Node 24, npm, uv, jq, curl,
shasum, Claude Code, Muse Code, agy and Codex CLI (or ChatGPT for Mac).
Upstream scripts and schemas are checksum-pinned. After a TUI version or server
change, regenerate the index with the pinned xAI scripts in a build directory
and copy it to `templates/plugin-index.json` before syncing.

## Release gate

After v1 promotion, build from live discovery and compare with the checked-in packages.

```sh
# Edit shared/environment.json so "stage" is "production".
python3 check_live.py
python3 release.py --out /tmp/mh-release
./validate.sh
```

`release.py` ignores the uncommitted stage switch when it compares rebuilt
packages with the checkout. `--out` keeps the uploadable ZIP files, including
`chatgpt.zip`. Without `--out`, the ZIPs are discarded after the parity check.

Stop on drift. Review the [shared listing and account tests](connector-directories.md)
and the platform guides before any submission. Paste-ready portal fields are in
[docs/submission.md](docs/submission.md). Acknowledgement text is in
[docs/acknowledgements.md](docs/acknowledgements.md). CI never submits or publishes.
