"""Check client endpoints, public links and local Markdown links. Python 3.9+."""

import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.error import HTTPError
from urllib.request import urlopen

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "server.json").read_text())
(remote,) = manifest["remotes"]
public = remote["url"]
site = manifest["websiteUrl"]
domain = urlsplit(site).hostname
scheme = "https://"
registry = "registry.modelcontextprotocol.io"
name = manifest["name"]
if (
    name != ".".join(reversed(domain.split("."))) + "/fountly"
    or site != scheme + "fountly.dev/"
    or remote != {"type": "streamable-http", "url": scheme + f"mcp.{domain}/public"}
):
    raise SystemExit("Unexpected Registry identity or endpoint")

signed = public.removesuffix("public") + "mcp"
listing = scheme + f"{registry}/v0.1/servers/{quote(name, safe='')}/versions/latest"
api = scheme + f"api.{domain}/v1/public/streams/"
claude = "https://claude.ai/plugins/id/plugin_017kq7aVbmhoo8WuRP4Xwhxa"
allowed = {
    claude,
    public,
    signed,
    listing,
    site,
    site + "brand/png/512.png",
    scheme + "static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
}
allowed.update(
    site + part
    for part in (
        "#get-access",
        ".well-known/security.txt",
        "streams/ai-models",
        "streams/bitcoin-market-drivers",
        "streams/prompt-caching",
    )
)
allowed.update(
    scheme + f"docs.{domain}/" + part
    for part in (
        "quickstart",
        "limits-and-errors",
        "first-stream",
        "mcp-reference",
    )
)
allowed.add(scheme + f"app.{domain}/keys")

allowed.update(
    url.replace("#get-access", "?ref=github#get-access")
    if "#" in url
    else url + "?ref=github"
    for url in tuple(allowed)
    if url.startswith((site + "streams/", scheme + f"docs.{domain}/"))
    or url == site + "#get-access"
)

files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode()
links = set()
for file in filter(None, files.split("\0")):
    path = root / file
    text = path.read_text()
    if re.search(r"(?i)http[:]//", text):
        raise SystemExit(f"Insecure URL in {file}")
    urls = set(re.findall(r"""https?://[^\s"'<>()`]+""", text))
    if file.startswith("clients/"):
        expected = signed if "/signed-in/" in file else public
        if urls != {expected}:
            raise SystemExit(f"Unexpected client endpoint in {file}")
    if file.startswith("examples/") and len(urls) != 1:
        raise SystemExit(f"Expected one public read in {file}")
    for url in urls:
        is_read = re.fullmatch(re.escape(api) + r"[a-f0-9]{32}/facts\?heading=\*", url)
        if (file.startswith("examples/") and not is_read) or (
            not is_read and url not in allowed
        ):
            raise SystemExit(f"Unexpected URL in {file}")
        links.add(url)
    if file.endswith(".md"):
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target in urls or target == "mailto:hello@" + domain:
                continue
            dest = (path.parent / target).resolve()
            if root not in dest.parents or not dest.is_file():
                raise SystemExit(f"Broken relative link in {file}")

if not {listing, public, signed, claude} <= links:
    raise SystemExit("Missing Registry or connection URL")
for url in sorted(links - {public, signed}):
    try:
        response = urlopen(url, timeout=20)
    except HTTPError as error:
        if url == claude and error.code == 403 and error.url == claude:
            print(
                "Claude listing: exact URL checked. HTTP 403, verify in a signed-in browser."
            )
            continue
        raise
    with response:
        if (
            response.status != 200
            or urlsplit(response.url).hostname != urlsplit(url).hostname
        ):
            raise SystemExit(f"Unexpected response for {url}")
        if url == listing:
            record = json.load(response)["server"]
            for field, value in manifest.items():
                if record.get(field) != value:
                    raise SystemExit(f"Registry mismatch in {field}")
        if url.startswith(api) and not json.load(response)["headings"]:
            raise SystemExit("Missing public headings")
print(
    f"Checked {len(links)} unique URLs, client endpoints, Registry metadata and relative links."
)
