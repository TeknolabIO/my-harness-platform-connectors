#!/usr/bin/env bash
# Run from a trusted checkout on a self-hosted Mac with the provider CLIs.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin:$PATH"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
out="$work/packages"
python3 -m unittest -v
python3 build.py shared/staging.json "$out"
claude plugin validate "$out/claude-marketplace" --strict
claude plugin validate "$out/claude" --strict --profile directory
muse plugins validate "$out/muse" --json
agy plugin validate "$out/antigravity" --strict --json

# Use a disposable Codex profile. Do not initiate login.
export CODEX_HOME="$work/codex"
mkdir "$CODEX_HOME"
cd "$out"
codex plugin marketplace add "$out/chatgpt-marketplace"
codex plugin add my-harness@teknolabio
codex mcp list --json | jq -e 'any(.[]; .name == "my-harness" and .enabled and
  .transport.url == "https://mcp.staging.my-harness.ai/setup")'

# Fetch only the upstream validator and index generator at a reviewed commit.
mkdir scripts
rev=dd067d5cc476abc4c5dbc845c71fe185a956f559
for script in plugin_catalog validate-catalog generate-plugin-index; do
  curl --retry 3 -fsSL "https://raw.githubusercontent.com/xai-org/plugin-marketplace/$rev/scripts/$script.py" -o "scripts/$script.py"
done
for kind in mcp plugin; do
  curl --retry 3 -fsSL "https://agent-plugins.org/schemas/1.0.0/$kind.schema.json" -o "$kind.schema.json"
done
shasum -a 256 -c <<'SUMS'
71f5d638d0659f36dd28ed677427c640e34d17efaff6e008aedbd690d8bf1ddf  scripts/plugin_catalog.py
87918ddd3b1d3b6f7d1c703a07f4c3deb6e5e601f1960670333f2766b81db425  scripts/validate-catalog.py
d21f868f986ed3d35ff589960e6dd492a034a89f532ff7792cca3288e26cafe5  scripts/generate-plugin-index.py
6539175bfcdf43085855183e86da40ea94b166547a72b47ae9a0a390516d3acb  mcp.schema.json
0a4aad95ce337878ad38802ebf0daa3fde76abe3f65400c86bcbb1ec0b3ab883  plugin.schema.json
SUMS
python3 scripts/generate-plugin-index.py --check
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
