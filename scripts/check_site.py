#!/usr/bin/env python3
"""Check the exact public payload, page links, and metadata before deployment."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
BASE_PATH = "/freewaygo-website/"
HOST = "quiveryang.github.io"
EXPECTED = {
    ".nojekyll", "index.html", "404.html", "privacy/index.html",
    "support/index.html", "delete-account/index.html", "sources/index.html",
    "app-ads.txt", "robots.txt", "sitemap.xml", "assets/site.css",
    "assets/site.js", "assets/journey.svg", "assets/app-icon.png",
    "assets/leopard-cat.webp", "assets/kandelia.webp", "assets/taipei101.webp",
}
errors = []

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links = path, set(), []
        self.h1s = 0
        self.title = False
        self.description = False
        self.canonical = False
        self.lang = False

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                errors.append(f"{self.path}: duplicate ID {attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "h1": self.h1s += 1
        if tag == "html": self.lang = attrs.get("lang") == "zh-Hant-TW"
        if tag == "title": self.title = True
        if tag == "meta" and attrs.get("name") == "description":
            self.description = bool(attrs.get("content"))
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href", "").startswith(f"https://{HOST}{BASE_PATH}")
        if tag == "img" and "alt" not in attrs:
            errors.append(f"{self.path}: image missing alt")
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

actual = set()
for file in SITE.rglob("*"):
    if file.is_symlink(): errors.append(f"Symlink in public payload: {file}")
    if file.is_file(): actual.add(file.relative_to(SITE).as_posix())
if actual != EXPECTED:
    errors.append(f"Public payload changed; inspect before updating allowlist. Unexpected: {actual - EXPECTED}; missing: {EXPECTED - actual}")

pages = {}
for file in sorted(SITE.rglob("*.html")):
    page = Page(file.relative_to(SITE))
    text = file.read_text()
    page.feed(text)
    pages[file.resolve()] = page
    if page.h1s != 1: errors.append(f"{page.path}: expected one H1, got {page.h1s}")
    if not all((page.title, page.description, page.canonical, page.lang)):
        errors.append(f"{page.path}: missing title, description, canonical, or language")

for file, page in pages.items():
    for link in page.links:
        u = urlsplit(link)
        if u.scheme in {"mailto", "tel"}: continue
        if u.netloc and u.netloc.lower() != HOST: continue
        if u.scheme and u.scheme not in {"https", "http"}:
            errors.append(f"{page.path}: unexpected scheme: {link}")
            continue
        path = unquote(u.path)
        if path.startswith("/"):
            if not path.startswith(BASE_PATH):
                errors.append(f"{page.path}: link escapes project path: {link}")
                continue
            target = SITE / path[len(BASE_PATH):]
        else:
            target = file.parent / path if path else file
        if target.is_dir(): target = target / "index.html"
        target = target.resolve()
        if not target.is_relative_to(SITE.resolve()) or not target.is_file():
            errors.append(f"{page.path}: broken local link: {link}")
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(f"{page.path}: broken anchor: {link}")

secrets = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|AIza[0-9A-Za-z_-]{30,}|gh[pousr]_[0-9A-Za-z]{25,}|github_pat_[0-9A-Za-z_]+")
for path in actual:
    file = SITE / path
    if file.suffix in {".html", ".css", ".js", ".txt", ".svg", ".xml"}:
        if secrets.search(file.read_text()): errors.append(f"Possible credential in {path}")
if not re.fullmatch(r"google\.com, pub-\d{16}, DIRECT, f08c47fec0942fa0\s*", (SITE / "app-ads.txt").read_text()):
    errors.append("Unexpected app-ads.txt format")
tree = ET.parse(SITE / "sitemap.xml")
for loc in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
    url = urlsplit(loc.text)
    target = SITE / url.path.removeprefix(BASE_PATH) / "index.html"
    if url.netloc != HOST or not target.is_file(): errors.append(f"Invalid sitemap URL: {loc.text}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
total = sum((SITE / name).stat().st_size for name in actual)
print(f"PASS: {len(pages)} HTML pages, local links and anchors, metadata, {len(actual)} approved public files ({total:,} bytes).")
