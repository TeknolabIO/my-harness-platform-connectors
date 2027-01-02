"""Single switch between staging rehearsal and production release checks."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAGES = {
    "staging": {
        "site": "staging.my-harness.ai",
        "discovery_fixture": ROOT / "shared" / "staging.json",
        "discovery_url": "https://mcp.staging.my-harness.ai/.well-known/oauth-authorization-server",
    },
    "production": {
        "site": "my-harness.ai",
        "discovery_fixture": ROOT / "shared" / "production.json",
        "discovery_url": "https://mcp.my-harness.ai/.well-known/oauth-authorization-server",
    },
}


def load(stage=None):
    if stage is None:
        stage = json.loads((ROOT / "shared" / "environment.json").read_text())["stage"]
    if stage not in STAGES:
        raise SystemExit("shared/environment.json stage must be staging or production")
    return stage, STAGES[stage]
