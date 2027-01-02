"""Rebuild packages from live discovery for the stage in shared/environment.json."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen

from environment import ROOT, load

SWITCH = "shared/environment.json"


def fetch_discovery(url, dest):
    with urlopen(url, timeout=30) as response:
        if response.status != 200 or response.url != url:
            raise SystemExit(f"{url} returned {response.status} from {response.url}")
        dest.write_bytes(response.read())


def package_drift():
    diff = subprocess.run(
        ["git", "diff", "--exit-code", "--", ".", f":!{SWITCH}"],
        cwd=ROOT, capture_output=True, text=True)
    status = subprocess.run(
        ["git", "status", "--porcelain", "--", ".", f":!{SWITCH}"],
        cwd=ROOT, capture_output=True, text=True, check=True)
    return diff.returncode != 0 or bool(status.stdout.strip())


def export_zips(source, destination):
    destination.mkdir(parents=True, exist_ok=True)
    if any(destination.iterdir()):
        raise SystemExit("Use an empty --out directory")
    for path in sorted(source.glob("*.zip")):
        shutil.copyfile(path, destination / path.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Empty directory for the built ZIP files")
    args = parser.parse_args()
    stage, cfg = load()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        discovery = work / "discovery.json"
        fetch_discovery(cfg["discovery_url"], discovery)
        output = work / "packages"
        command = [sys.executable, str(ROOT / "build.py"), str(discovery), str(output),
                   "--site", cfg["site"]]
        if stage == "production":
            command.append("--sync")
        subprocess.check_call(command)
        print("Built", stage, "packages from", cfg["discovery_url"])
        if args.out:
            export_zips(output, args.out)
            print("Wrote ZIP files to", args.out)
        if stage == "production":
            if package_drift():
                raise SystemExit("Production rebuild drifted from the committed packages")
            print("Committed production packages match live discovery")
        else:
            print("Staging rebuild is rehearsal only. Do not submit these artifacts.")


if __name__ == "__main__":
    main()
