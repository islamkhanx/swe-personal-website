"""Verify a deployed static site, its API and the API's PostgreSQL connection."""
import argparse
import json
import re
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def fetch(url, status=200, **options):
    try:
        reply = urlopen(Request(url, **options), timeout=90)
    except HTTPError as error:
        reply = error
    with reply:
        if reply.status != status:
            raise RuntimeError(f"{url}: expected {status}, received {reply.status}")
        return reply.headers, reply.read()


def verify(site, expected):
    _, raw = fetch(site + "/release.json")
    release = json.loads(raw)
    api = release["apiOrigin"]
    assert api.startswith("https://") and release["revision"] == expected, "Static revision or API origin"
    _, raw = fetch(api + "/healthz")
    assert json.loads(raw) == {"status": "ok", "revision": expected}, "API, worker or database readiness"
    _, raw = fetch(api + "/api/voice/config")
    assert json.loads(raw)["publishable_key"].startswith(("pk_test_", "pk_live_")), "Clerk configuration"
    metadata_url = api + "/.well-known/oauth-protected-resource/mcp"
    _, raw = fetch(metadata_url)
    metadata = json.loads(raw)
    assert metadata["resource"] == api + "/mcp"
    assert len(metadata["authorization_servers"]) == 1 and metadata["authorization_servers"][0].startswith("https://")
    assert set(metadata["scopes_supported"]) == {"storyboards:read", "interviews:read"}
    for method in ("GET", "POST"):
        headers, _ = fetch(api + "/mcp", status=401, method=method)
        assert metadata_url in headers["WWW-Authenticate"] and "no-store" in headers["Cache-Control"]
    for locale in ("kk", "ru", "en"):
        for page in ("", "projects", "contact", "privacy", "projects/storyboard", "projects/interview",
                     "app/interviews", "app/storyboards", "app/interviews/00000000-0000-4000-a000-000000000000",
                     "app/storyboards/00000000-0000-4000-a000-000000000000"):
            headers, body = fetch(f"{site}/{locale}/{page}")
            assert "text/html" in headers["Content-Type"] and f'lang="{locale}"'.encode() in body, (locale, page)
        headers, body = fetch(f"{site}/voice-assets/q1-{locale}-1.mp3")
        assert headers["Content-Type"].startswith("audio/") and len(body) > 1000, locale
    for route in ("/api/profile/en/details", "/api/video/storyboards", "/api/voice/interviews"):
        headers, _ = fetch(api + route, status=401, headers={"Origin": site})
        assert headers["Access-Control-Allow-Origin"] == site and "no-store" in headers["Cache-Control"], route
    render_endpoint = api + "/api/video/storyboards/00000000-0000-4000-a000-000000000000/video?revision=1"
    headers, _ = fetch(render_endpoint, method="POST", status=401, headers={"Origin": site})
    assert headers["Access-Control-Allow-Origin"] == site and "no-store" in headers["Cache-Control"]
    headers, _ = fetch(api + "/api/voice/interviews", method="OPTIONS", headers={
        "Origin": site, "Access-Control-Request-Method": "PUT",
        "Access-Control-Request-Headers": "authorization,content-type",
    })
    assert headers["Access-Control-Allow-Origin"] == site
    print(f"PASS {expected} | {site} | {api} | 30 localized routes, audio assets, Clerk config, private API boundaries, CORS, worker and PostgreSQL")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", help="Static site's public HTTPS origin")
    parser.add_argument("commit", help="Full Git revision deployed to both services")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}", args.commit) or not args.site.startswith("https://"):
        parser.error("Supply the HTTPS site URL and 40-character Git SHA")
    verify(args.site.rstrip("/"), args.commit)
