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
        manifest = json.loads((ROOT / platform / "plugin.json").read_text().replace(
            "https://my-harness.ai/", web + "/"))
        server = {"type": "streamable-http", "url": origin + "/setup"}
        config = {"mcpServers": {NAME: server}}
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
            # The TUI catalog discovers .mcp.json. Keep it separate from
            # the Agents Window bundle to avoid duplicate servers.
            write(output / ".grok-plugin/plugin-index.json",
                  json.loads((ROOT / "grok/plugin-index.json").read_text()))
            tui = output / "external_plugins" / NAME
            write(tui / ".mcp.json", {"mcpServers": {NAME: {"type": "http", "url": server["url"]}}})
            write(output / ".grok-plugin/marketplace.json", {
                "name": "teknolabio", "owner": {"name": "TeknolabIO"},
                "plugins": [{"name": NAME, "source": "./external_plugins/" + NAME,
                             "description": manifest["description"], "category": "development",
                             "homepage": manifest["homepage"], "version": manifest["version"]}]
            })
        (folder / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
        if platform != "claude":
            (folder / "logo.png").write_bytes(logo)
        (folder / "README.md").write_text((ROOT / "shared/README.md").read_text().replace("{{site}}", site))
        if platform == "grok":
            for asset in ("logo.png", "LICENSE", "README.md"):
                (tui / asset).write_bytes((folder / asset).read_bytes())
        if platform in ("claude", "chatgpt"):
            market = output / (platform + "-marketplace")
            index = ".claude-plugin" if platform == "claude" else ".agents/plugins"
            write(market / index / "marketplace.json",
                  json.loads((ROOT / platform / "marketplace.json").read_text()))
            plugin = market / "plugins" / NAME
            if platform == "claude":
                with (folder / "README.md").open("a") as readme:
                    readme.write("\nAfter adding the TeknolabIO marketplace, run "
                                 "`/plugin install my-harness@teknolabio`.\n")
                shutil.copytree(folder, plugin)
            else:
                # Codex 0.180 alpha installs the portable manifest but ignores
                # its MCP entry. Keep the documented fallback separate.
                manifest.pop("$schema")
                manifest["interface"] = manifest.pop("extensions")["com.openai"]["interface"]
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
    args = parser.parse_args()
    build(args.output, args.site, json.loads(args.discovery.read_text()))
