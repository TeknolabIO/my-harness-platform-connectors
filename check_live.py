"""Exercise public discovery and DCR without a login or any persistent registration."""
import argparse
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def fetch(url, payload=None, expected=200):
    req = Request(url, data=None if payload is None else json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"} if payload is not None else {})
    try:
        response = urlopen(req, timeout=15)
    except HTTPError as err:
        response = err
    with response:
        check(response.url == url and response.status == expected, f"{url} returned {response.status}")
        return response.headers, response.read().decode()


def verify(stage):
    metadata = json.loads((Path(__file__).parent / "shared" / (stage + ".json")).read_text())
    origin = metadata["issuer"]
    site = "https://" + ("staging." if stage == "staging" else "") + "my-harness.ai"
    check(origin == site.replace("https://", "https://mcp."), "unexpected host")
    for page, marker in [("developers", 'id="connectors"'), ("privacy", "Privacy Policy"),
                         ("terms", "Terms of Service")]:
        url = f"{site}/{page}/"
        html = fetch(url)[1]
        check(marker in html and "mailto:hi@my-harness.ai" in html, url)
        if stage == "production":
            for text in ('id="directory-access"', '<details lang="pt-BR">', '<details lang="es">'):
                check(text in html, f"{url} missing {text}")
        print("Verified", url)

    resource = origin + "/.well-known/oauth-protected-resource/setup"
    headers, _ = fetch(origin + "/setup", {}, 401)
    check(f'resource_metadata="{resource}"' in headers.get("WWW-Authenticate", ""), "challenge")
    protected = json.loads(fetch(resource)[1])
    check(protected["resource"] == origin + "/setup" and protected["authorization_servers"] == [origin]
          and set(protected["scopes_supported"]) == {"openid", "myharness/state.read"}, "resource")
    auth = json.loads(fetch(origin + "/.well-known/oauth-authorization-server")[1])
    check(all(auth[k] == v for k, v in metadata.items()), "discovery drift")
    check(auth["code_challenge_methods_supported"] == ["S256"]
          and auth["token_endpoint_auth_methods_supported"] == ["none"]
          and set(auth["grant_types_supported"]) == {"authorization_code", "refresh_token"}, "OAuth")
    redirects = [
        "https://claude.ai/api/mcp/auth_callback",
        "https://chatgpt.com/connector_platform_oauth_redirect",
        "http://127.0.0.1:4192/oauth/callback",
        "https://www.cursor.com/agents/mcp/oauth/callback",
        "http://localhost:8787/callback",
        "https://agent.meta.ai/api/hatch/oauth/callback",
        "https://antigravity.google/oauth-callback",
        "https://antigravity.google.com/oauth/callback",
    ]
    body = {"redirect_uris": redirects, "token_endpoint_auth_method": "none"}
    registered = json.loads(fetch(origin + "/register", body, 201)[1])
    check(registered.get("client_id") and "client_secret" not in registered
          and all(registered[k] == v for k, v in body.items()), "public DCR")
    fetch(origin + "/register", {"redirect_uris": ["https://example.invalid/callback"]}, 400)
    print("Verified challenge, discovery, PKCE metadata, eight redirects and rejection", origin)


if __name__ == "__main__":
    from environment import load

    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["staging", "production"], nargs="?")
    args = parser.parse_args()
    stage, _ = load(args.stage)
    verify(stage)
