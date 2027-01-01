#!/usr/bin/env bash
# Print a single catalog entry for a reviewed release commit. Never publish.
set -euo pipefail
cd "$(dirname "$0")"
sha=$(git rev-parse --verify --end-of-options "${1:?provide a release tag or commit}^{commit}")
git show "$sha:.grok-plugin/marketplace.json" | jq -e --arg sha "$sha" '
  .plugins[0] | .source = {
    source: "url",
    url: "https://github.com/TeknolabIO/my-harness-platform-connectors.git",
    path: "grok-tui", sha: $sha
  }'
