#!/usr/bin/env bash
# Run from a trusted checkout on a self-hosted Mac with the provider CLIs.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin:$PATH"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
repo="$PWD"
sha=$(git rev-parse HEAD)
python3 -m unittest -v
python3 build.py shared/production.json "$work/packages" --site my-harness.ai
python3 build.py shared/staging.json "$work/staging"
for out in "$work/packages" "$work/staging"; do
  claude plugin validate "$out" --strict
  claude plugin validate "$out/claude" --strict --profile directory
  muse plugins validate "$out/muse" --json
  agy plugin validate "$out/antigravity" --strict --json
  (
    cd "$out"
    export HOME="$out-profile"
    export CODEX_HOME="$HOME/.codex"
    mkdir -p "$CODEX_HOME"
    claude plugin marketplace add "$out"
    claude plugin install my-harness@teknolabio
    agy plugin install "$out/antigravity"
    codex plugin marketplace add "$out"
    codex plugin add my-harness@teknolabio
    url=$(jq -r '.mcpServers[].url' chatgpt/mcp.json)
    codex mcp list --json | jq -e --arg url "$url" 'any(.[]; .name == "my-harness" and .enabled and .transport.url == $url)'
    muse plugins marketplace add teknolabio "$out/muse" --json | jq -e '.marketplace.plugin_count == 1'
    muse plugins install my-harness@teknolabio --json | jq -e '.installed.id == "my-harness"'
  )
done
cd "$work/packages"

# Fetch reviewed upstream validators into the temporary build only.
mkdir scripts
rev=dd067d5cc476abc4c5dbc845c71fe185a956f559
for script in plugin_catalog validate-catalog generate-plugin-index; do
  curl --retry 3 -fsSL "https://raw.githubusercontent.com/xai-org/plugin-marketplace/$rev/scripts/$script.py" -o "scripts/$script.py"
done
cursor_rev=6806285baa693aa11896f68bdb1b9d12d54ff779
mkdir schemas
for file in scripts/validate-plugins.mjs schemas/marketplace.schema.json schemas/plugin.schema.json; do
  curl --retry 3 -fsSL "https://raw.githubusercontent.com/cursor/plugins/$cursor_rev/$file" -o "$file"
done
for kind in mcp plugin; do
  curl --retry 3 -fsSL "https://agent-plugins.org/schemas/1.0.0/$kind.schema.json" -o "$kind.schema.json"
done
shasum -a 256 -c <<'SUMS'
9525c6798458e3d35da294d6202fa90d68034a9e0c70b562d3edb3cd9a4dda70  scripts/validate-plugins.mjs
50c85058bf329588401fd2fc93180a574fa64abbb6c2606400febfb6f4d094e8  schemas/marketplace.schema.json
31db124b1c7e43c22abb13ebf7e7c74556482e480fd492b80638d815c85b96b1  schemas/plugin.schema.json
71f5d638d0659f36dd28ed677427c640e34d17efaff6e008aedbd690d8bf1ddf  scripts/plugin_catalog.py
87918ddd3b1d3b6f7d1c703a07f4c3deb6e5e601f1960670333f2766b81db425  scripts/validate-catalog.py
d21f868f986ed3d35ff589960e6dd492a034a89f532ff7792cca3288e26cafe5  scripts/generate-plugin-index.py
6539175bfcdf43085855183e86da40ea94b166547a72b47ae9a0a390516d3acb  mcp.schema.json
0a4aad95ce337878ad38802ebf0daa3fde76abe3f65400c86bcbb1ec0b3ab883  plugin.schema.json
SUMS
cp "$repo"/.github/validation/package*.json .
npm ci --ignore-scripts --no-audit --no-fund
node scripts/validate-plugins.mjs
python3 scripts/generate-plugin-index.py --check
python3 scripts/validate-catalog.py
# Exercise the future remote entry separately from the local index.
"$repo/grok-entry.sh" "$sha" | jq '{plugins: [.]}' > .grok-plugin/marketplace.json
python3 scripts/validate-catalog.py
uv run --no-project --with jsonschema==4.25.1 python - <<'PY'
import json
from pathlib import Path
import jsonschema

for kind in ('plugin', 'mcp'):
    schema = json.loads(Path(kind + '.schema.json').read_text())
    for host in ('muse', 'grok', 'chatgpt'):
        data = json.loads((Path(host) / (kind + '.json')).read_text())
        if host == 'chatgpt' and kind == 'mcp':
            # OpenAI adds a required field absent from the base 1.0.0 schema.
            # test_build checks the extension separately.
            data['mcpServers']['my-harness'].pop('extensions')
        jsonschema.validate(data, schema)
        print(host, kind, 'base schema OK')
PY
