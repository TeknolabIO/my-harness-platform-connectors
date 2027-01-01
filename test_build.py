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
                        local = root / "chatgpt-marketplace/plugins/my-harness"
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
