#!/usr/bin/env bash
# Validate the exact upstream diff in a disposable clone. Optionally export a binary patch.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
patch=${1:-}
if [[ -n "$patch" && "$patch" != /* ]]; then patch="$PWD/$patch"; fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
# Review workflow and script changes before updating this pin on self-hosted runners.
base=6806285baa693aa11896f68bdb1b9d12d54ff779
# Upstream launcher tests compute relative symlinks from TMPDIR to real paths.
# Resolve macOS /var -> /private/var and clean up the test fixtures on exit.
mkdir "$work/tmp"
export TMPDIR=$(cd "$work/tmp" && pwd -P)
git init -q "$work"
cd "$work"
git remote add origin https://github.com/cursor/plugins.git
git fetch -q --depth=1 origin "$base"
git checkout -q --detach "$base"
plugin=third_party/my-harness
test ! -e "$plugin"
cp -R "$src/$plugin" "$plugin"
cmp "$src/../shared/logo.png" "$plugin/assets/logo.png"
python3 - "$src" <<'PY'
import json
import sys
from pathlib import Path
from textwrap import indent

src = Path(sys.argv[1])
plugin = Path("third_party/my-harness")
entry = json.loads((src / "marketplace-entry.json").read_text())
manifest = json.loads((plugin / ".cursor-plugin/plugin.json").read_text())
if entry != dict(name="my-harness", source=str(plugin), description=manifest["description"]):
    sys.exit("Marketplace entry and plugin disagree")
server = dict(type="http", url="https://mcp.my-harness.ai/setup", placement="server")
if manifest.get("mcpServers") != "./mcp.json" or json.loads((plugin / "mcp.json").read_text()) != {
    "mcpServers": {"my-harness": server}
}:
    sys.exit("Expected only the hosted production server")

# Insert before the next slug without reformatting existing entries.
def insert(path, anchor, addition):
    original = path.read_text()
    if original.count(anchor) != 1:
        sys.exit(f"Review insertion point in {path}")
    path.write_text(original.replace(anchor, addition + anchor))

insert(Path(".cursor-plugin/marketplace.json"), '    {\n      "name": "my-nexttrain",',
       indent(json.dumps(entry, indent=2), "    ") + ",\n")
insert(Path("README.md"), "| `my-nexttrain` |", (src / "README-row.md").read_text())
PY
git add -- README.md .cursor-plugin/marketplace.json "$plugin"
git diff --cached --check
head=$(git -c user.name=Validation -c user.email=test@example.invalid commit-tree "$(git write-tree)" -p "$base" -m "Test submission")
node scripts/check-new-plugin-pr.mjs "$base" "$head"
cp "$src"/../.github/validation/package*.json .
npm ci --ignore-scripts --no-audit --no-fund
node scripts/validate-plugins.mjs
node --test --test-reporter=spec scripts/test/*.test.mjs
node scripts/generate-pstack-harness-trees.mjs --check
node --disable-warning=ExperimentalWarning --test --test-reporter=spec pstack/skills/*/scripts/test/*.test.ts
if [[ -n "$patch" ]]; then
  git diff --binary "$base" "$head" > "$patch"
fi
