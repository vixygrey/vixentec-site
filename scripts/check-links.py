#!/usr/bin/env python3
"""Check that every local link and asset in site/ resolves.

Reads every href, src and srcset in site/**/*.html, and every url() and @import in
site/**/*.css. Each local reference must name a file inside site/, and each #fragment
must name an id (or an <a name>) on the page it points at. A root-relative path starts
at site/, and a path ending in / means that folder's index.html.

External links (http:, https:, mailto: and the like) are left to the scheduled
external check (#22). Python 3.11 or later, standard library only.

Usage: scripts/check-links.py [SITE_DIR]   (SITE_DIR defaults to site)
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

URL_ATTRIBUTES = {"href", "src"}
CSS_URL = re.compile(r"""url\(\s*(?P<q>["']?)(?P<url>.*?)(?P=q)\s*\)""")
CSS_IMPORT = re.compile(r"""@import\s+(?P<q>["'])(?P<url>.*?)(?P=q)""")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)


class Page(HTMLParser):
    """Collects one HTML page's references and the fragment targets it defines."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[int, str, str]] = []  # (line, attribute, url)
        self.anchors: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        for name, value in attrs:
            if value is None:
                continue
            if name == "id" or (tag == "a" and name == "name"):
                self.anchors.add(value)
            elif name in URL_ATTRIBUTES:
                self.references.append((line, name, value.strip()))
            elif name == "srcset":
                for candidate in value.split(","):
                    url = candidate.strip().split()[0] if candidate.strip() else ""
                    if url:
                        self.references.append((line, name, url))

    handle_startendtag = handle_starttag


def is_external(url: str) -> bool:
    """True for a URL with a scheme (https:, mailto:, data:, ...) or a network host."""
    parts = urlsplit(url)
    return bool(parts.scheme or parts.netloc)


def resolve(site: Path, source: Path, path: str) -> Path:
    """The file a local path names, from the file that references it."""
    path = unquote(path)
    if not path:
        return source
    base = site if path.startswith("/") else source.parent
    target = (base / path.lstrip("/")).resolve()
    if path.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "site").resolve()
    if not site.is_dir():
        print(f"check-links: {site} is not a folder", file=sys.stderr)
        return 2

    pages: dict[Path, Page] = {}
    for html in sorted(site.rglob("*.html")):
        page = Page()
        page.feed(html.read_text(encoding="utf-8"))
        page.close()
        pages[html.resolve()] = page

    problems: list[str] = []

    def check(source: Path, where: str, url: str) -> None:
        if not url or is_external(url):
            return
        parts = urlsplit(url)
        target = resolve(site, source, parts.path)
        shown = target.relative_to(site.parent) if target.is_relative_to(site.parent) else target
        if not target.is_relative_to(site):
            problems.append(f"{where}: {url!r} points outside {site.name}/ ({shown})")
        elif not target.is_file():
            problems.append(f"{where}: {url!r} names {shown}, which does not exist")
        elif parts.fragment and target.suffix == ".html":
            fragment = unquote(parts.fragment)
            if fragment not in pages[target].anchors:
                problems.append(f"{where}: {url!r} names #{fragment}, which {shown} has no id for")

    for html, page in pages.items():
        shown = html.relative_to(site.parent)
        for line, attribute, url in page.references:
            check(html, f"{shown}:{line} {attribute}", url)

    for css in sorted(site.rglob("*.css")):
        shown = css.relative_to(site.parent)
        text = CSS_COMMENT.sub(lambda m: "\n" * m.group().count("\n"), css.read_text(encoding="utf-8"))
        for pattern in (CSS_URL, CSS_IMPORT):
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                check(css.resolve(), f"{shown}:{line}", match.group("url").strip())

    for problem in problems:
        print(f"check-links: {problem}", file=sys.stderr)
    if problems:
        print(f"check-links: {len(problems)} broken local link(s) in {site.name}/", file=sys.stderr)
        return 1
    print(f"check-links: every local link and asset in {site.name}/ resolves ({len(pages)} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
