"""Build directory bundles offline from a reviewed RFC 8414 discovery snapshot."""

import argparse
import json
import shutil
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
SPEC = "https://agent-plugins.org/schemas/1.0.0/"
NAME = "my-harness"


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def build(output, site, metadata):
    origin = "https://mcp." + site
    web = "https://" + site
    auth = origin + "/oauth/authorize"
    register = origin + "/register"
    token = metadata.get("token_endpoint", "")
    if (metadata.get("issuer") != origin or metadata.get("authorization_endpoint") != auth
            or metadata.get("registration_endpoint") != register
            or token != origin + "/oauth/token"):
        raise ValueError("Review the discovery endpoints for this environment")

    logo = (ROOT / "shared/logo.png").read_bytes()

    if output.exists() and any(output.iterdir()):
        raise ValueError("Use a fresh output directory")

    for platform in ("claude", "chatgpt", "grok", "muse", "antigravity"):
        folder = output / platform
        folder.mkdir(parents=True)
        manifest = json.loads((ROOT / "templates" / (platform + ".json")).read_text().replace(
            "https://my-harness.ai/", web + "/"))
        server = {"type": "streamable-http", "url": origin + "/setup"}
        config = {"mcpServers": {NAME: server}}
        if platform in ("grok", "muse"):
            # The portable schema has no top-level logo property.
            manifest["extensions"] = {"com.openai": {"interface": {"logo": "./logo.png"}}}
        if platform == "claude":
            (folder / ".claude-plugin").mkdir()
            (folder / ".claude-plugin/icon.png").write_bytes(logo)
            server["type"] = "http"
            write(folder / ".claude-plugin/plugin.json", manifest)
            write(folder / ".mcp.json", config)
        elif platform == "antigravity":
            write(folder / "plugin.json", manifest)
            write(folder / "mcp_config.json", {"mcpServers": {NAME: {"serverUrl": server["url"]}}})
        elif platform == "chatgpt":
            config["$schema"] = SPEC + "mcp.schema.json"
            server["extensions"] = {"com.openai": {"auth": {
                "type": "oauth", "authorizationUrl": auth, "tokenUrl": token,
                "registrationUrl": register, "client": {"mode": "dcr"}
            }}}
            write(folder / "plugin.json", manifest)
            write(folder / "mcp.json", config)
        else:
            config["$schema"] = SPEC + "mcp.schema.json"
            write(folder / "plugin.json", manifest)
            write(folder / "mcp.json", config)
        if platform == "grok":
            # Keep the TUI dotfile out of the portable Agents Window package.
            tui = output / "grok-tui"
            native = {k: v for k, v in manifest.items() if k not in ("$schema", "extensions")}
            # Cursor's native schema allows author.name and author.email only.
            native["author"] = {k: v for k, v in native["author"].items() if k != "url"}
            native.update(displayName="My Harness", logo="./logo.png")
            write(folder / ".cursor-plugin/plugin.json", native)
            write(tui / ".grok-plugin/plugin.json", native)
            write(tui / ".mcp.json", {"mcpServers": {NAME: {"type": "http", "url": server["url"]}}})
            write(output / ".grok-plugin/plugin-index.json",
                  json.loads((ROOT / "templates/plugin-index.json").read_text()))
            for host, source in (("cursor", "grok"), ("grok", "./grok-tui")):
                entry = dict(name=NAME, description=native["description"], source=source)
                if host == "grok":
                    entry.update(category="development", version=native["version"], homepage=native["homepage"])
                write(output / f".{host}-plugin/marketplace.json", {
                    "name": "teknolabio", "owner": {"name": "TeknolabIO"}, "plugins": [entry]
                })
        if platform == "muse":
            # Muse otherwise discovers the Codex fallback and rejects HTTP.
            write(folder / ".agents/plugins/marketplace.json", {
                "name": "teknolabio",
                "plugins": [{"name": NAME, "source": {"source": "local", "path": "./"}}]
            })
        (folder / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
        if platform != "claude":
            (folder / "logo.png").write_bytes(logo)
        (folder / "README.md").write_text((ROOT / "shared/README.md").read_text().replace("{{site}}", site))
        if platform == "grok":
            for asset in ("logo.png", "LICENSE", "README.md"):
                (tui / asset).write_bytes((folder / asset).read_bytes())
        if platform in ("claude", "chatgpt"):
            template = "claude" if platform == "claude" else "codex"
            index = ".claude-plugin" if platform == "claude" else ".agents/plugins"
            write(output / index / "marketplace.json",
                  json.loads((ROOT / "templates" / (template + "-marketplace.json")).read_text()))
            plugin = output / "codex"
            if platform == "claude":
                with (folder / "README.md").open("a") as readme:
                    readme.write("\nAfter adding the TeknolabIO marketplace, run "
                                 "`/plugin install my-harness@teknolabio`.\n")
            else:
                # Codex 0.180 alpha installs the portable manifest but ignores
                # its MCP entry. Keep the documented fallback separate.
                manifest.pop("$schema")
                openai = manifest.pop("extensions")["com.openai"]
                manifest["interface"] = openai.pop("interface")
                if openai:
                    manifest["extensions"] = {"com.openai": openai}
                manifest["mcpServers"] = "./.mcp.json"
                write(plugin / ".codex-plugin/plugin.json", manifest)
                server.pop("type")
                write(plugin / ".mcp.json", {"mcpServers": {NAME: server}})
                for asset in ("logo.png", "LICENSE", "README.md"):
                    shutil.copyfile(folder / asset, plugin / asset)
        with ZipFile(output / (platform + ".zip"), "x", ZIP_DEFLATED) as bundle:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(folder))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("discovery", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--site", choices=["staging.my-harness.ai", "my-harness.ai"],
                        default="staging.my-harness.ai")
    parser.add_argument("--sync", action="store_true", help="Refresh committed production files")
    args = parser.parse_args()
    if args.sync and args.site != "my-harness.ai":
        parser.error("--sync requires production discovery")
    build(args.output, args.site, json.loads(args.discovery.read_text()))
    if args.sync:
        for path in args.output.rglob("*"):
            if path.is_file() and path.suffix != ".zip":
                target = ROOT / path.relative_to(args.output)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
