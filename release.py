"""Rebuild packages from live discovery for the stage in shared/environment.json."""

import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen

from environment import ROOT, load


def main():
    stage, cfg = load()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        discovery = work / "discovery.json"
        with urlopen(cfg["discovery_url"], timeout=30) as response:
            discovery.write_bytes(response.read())
        output = work / "packages"
        command = [sys.executable, str(ROOT / "build.py"), str(discovery), str(output),
                   "--site", cfg["site"]]
        if stage == "production":
            command.append("--sync")
        subprocess.check_call(command)
        print("Built", stage, "packages from", cfg["discovery_url"])
        if stage == "production":
            drift = subprocess.run(["git", "diff", "--exit-code"], cwd=ROOT)
            if drift.returncode:
                raise SystemExit("Production rebuild drifted from the committed packages")
            print("Committed production packages match live discovery")
        else:
            print("Staging rebuild is rehearsal only. Do not submit these artifacts.")


if __name__ == "__main__":
    main()
