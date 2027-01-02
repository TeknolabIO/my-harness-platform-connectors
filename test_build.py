import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from build import build


class Bundles(unittest.TestCase):
    def test_staging(self):
        origin = "https://mcp.staging.my-harness.ai"
        metadata = dict(issuer=origin, authorization_endpoint=origin + "/oauth/authorize",
                        registration_endpoint=origin + "/register", token_endpoint=origin + "/oauth/token")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                build(root, "my-harness.ai", metadata)
            build(root, "staging.my-harness.ai", metadata)
            for name in ("claude", "muse", "antigravity", "grok", "chatgpt"):
                with ZipFile(root / (name + ".zip")) as z:
                    self.assertIn("README.md", z.namelist())
                    self.assertIn("LICENSE", z.namelist())
                    config = {"claude": ".mcp.json", "antigravity": "mcp_config.json"}.get(name, "mcp.json")
                    server = json.loads(z.read(config))["mcpServers"]["my-harness"]
                    self.assertEqual(server.get("url", server.get("serverUrl")), origin + "/setup")
                    if name == "chatgpt":
                        manifest = json.loads(z.read("plugin.json"))
                        self.assertIn("interface", manifest["extensions"]["com.openai"])
                        auth = server["extensions"]["com.openai"]["auth"]
                        self.assertEqual(auth, {
                            "type": "oauth", "client": {"mode": "dcr"},
                            "authorizationUrl": metadata["authorization_endpoint"],
                            "registrationUrl": metadata["registration_endpoint"],
                            "tokenUrl": metadata["token_endpoint"],
                        })
                        local = root / "codex"
                        compat = json.loads((local / ".mcp.json").read_text())
                        self.assertEqual(compat["mcpServers"]["my-harness"], {
                            "url": origin + "/setup", "extensions": server["extensions"]
                        })
                    for path in z.namelist():
                        if path.endswith((".json", ".md")):
                            self.assertNotIn(b"https://my-harness.ai", z.read(path))
                            self.assertNotIn(b"https://mcp.my-harness.ai", z.read(path))
            catalog = json.loads((root / ".grok-plugin/marketplace.json").read_text())
            self.assertTrue((root / catalog["plugins"][0]["source"] / ".mcp.json").is_file())

    def test_environment_boundaries(self):
        staging = json.loads(Path("shared/staging.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            for key in staging:
                with self.subTest(key=key), self.assertRaises(ValueError):
                    build(output, "staging.my-harness.ai", {**staging, key: "https://example.org"})
            release = {key: value.replace("staging.", "") for key, value in staging.items()}
            build(output, "my-harness.ai", release)
            for path in output.rglob("*.json"):
                self.assertNotIn("staging.", path.read_text())
            with self.assertRaises(ValueError):
                build(output, "staging.my-harness.ai", staging)

    def test_declarative_packages(self):
        origin = "https://mcp.my-harness.ai"
        for host in ("claude", "chatgpt", "codex", "muse", "grok", "grok-tui", "antigravity"):
            folder = Path(host)
            with self.subTest(host=host):
                configs = [p for p in folder.rglob("*mcp*.json")]
                self.assertEqual(len(configs), 1)
                servers = json.loads(configs[0].read_text())["mcpServers"]
                expected = {"url": origin + "/setup"}
                if host == "antigravity":
                    expected = {"serverUrl": origin + "/setup"}
                elif host != "codex":
                    expected["type"] = "http" if host in ("claude", "grok-tui") else "streamable-http"
                if host in ("chatgpt", "codex"):
                    expected["extensions"] = {"com.openai": {"auth": {
                        "type": "oauth", "client": {"mode": "dcr"},
                        "authorizationUrl": origin + "/oauth/authorize",
                        "tokenUrl": origin + "/oauth/token",
                        "registrationUrl": origin + "/register",
                    }}}
                self.assertEqual(servers, {"my-harness": expected})
                manifests = list(folder.rglob("plugin.json"))
                self.assertEqual(len(manifests), 2 if host == "grok" else 1)
                for path in manifests:
                    plugin = json.loads(path.read_text())
                    self.assertFalse({"hooks", "skills", "scripts", "commands", "agents"} & plugin.keys())
                    self.assertEqual(plugin.get("mcpServers"), "./.mcp.json" if host == "codex" else None)

    def test_committed_packages(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            build(output, "my-harness.ai", json.loads(Path("shared/production.json").read_text()))
            for path in output.rglob("*"):
                if path.is_file() and path.suffix != ".zip":
                    relative = path.relative_to(output)
                    self.assertEqual(relative.read_bytes(), path.read_bytes(), str(relative))
            for package in ("claude", "chatgpt", "codex", "muse", "grok", "grok-tui", "antigravity"):
                folder = Path(package)
                self.assertEqual({p.relative_to(folder) for p in folder.rglob("*") if p.is_file()},
                                 {p.relative_to(output / folder) for p in (output / folder).rglob("*") if p.is_file()})
                readme = (folder / "README.md").read_text()
                for field in ("https://mcp.my-harness.ai/setup", "openid", "myharness/state.read"):
                    self.assertIn(field, readme)
                for path in folder.rglob("plugin.json"):
                    manifest = json.loads(path.read_text())
                    self.assertEqual(manifest["license"], "Apache-2.0")
                    self.assertEqual((folder / "LICENSE").read_bytes(), Path("LICENSE").read_bytes())
                    interface = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
                    if not interface:
                        interface = manifest.get("interface", {})
                    logo = manifest.get("logo") or interface.get("logo")
                    if package == "claude":
                        logo = ".claude-plugin/icon.png"
                    self.assertEqual((folder / logo).read_bytes(), Path("shared/logo.png").read_bytes())
                    if path.parent.name in (".cursor-plugin", ".grok-plugin"):
                        self.assertNotIn("url", manifest.get("author", {}))
                    if package in ("chatgpt", "codex"):
                        self.assertLessEqual(len(interface["shortDescription"]), 30)
                        self.assertLessEqual(len(interface["displayName"]), 30)
                        for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
                            self.assertTrue(interface[field].startswith("https://"))
                        review = manifest["extensions"]["com.openai"]["review"]
                        self.assertEqual(len(review["test_cases"]["positive"]), 5)
                        self.assertEqual(len(review["test_cases"]["negative"]), 3)
                        self.assertFalse(review["commerce"])
                        self.assertIn("release_notes", manifest["extensions"]["com.openai"]["publication"])

    def test_environment_switch(self):
        from environment import load
        from release import SWITCH, package_drift
        stage, cfg = load()
        self.assertIn(stage, ("staging", "production"))
        self.assertEqual(json.loads(Path("shared/environment.json").read_text())["stage"], stage)
        self.assertTrue(cfg["discovery_url"].startswith("https://mcp."))
        self.assertEqual(SWITCH, "shared/environment.json")
        path = Path(SWITCH)
        original = path.read_text()
        before = package_drift()
        try:
            path.write_text('{\n  "stage": "production"\n}\n')
            self.assertEqual(package_drift(), before)
        finally:
            path.write_text(original)
