#!/usr/bin/env python3
"""Check that site/'s markup holds nothing its Content-Security-Policy would block.

The CSP (design §4) is `default-src 'none'; style-src 'self'; ...`, with no script-src and
no 'unsafe-inline', so a browser silently drops any script and any inline style. This
fails on them in site/**/*.html and site/**/*.svg instead:
- a <script> or <style> element;
- an on...= event-handler attribute;
- a style= attribute (html-validate catches these in HTML, but not in the SVGs);
- an attribute whose value is a javascript: URL.

It also fails unless every HTML page links exactly one stylesheet, the same
/css/site.vN.css on every page, and that file exists (design §5: a CSS change renames
the file and updates every page's <link> in the same commit).

Python 3.11 or later, standard library only.

Usage: scripts/check-markup.py [SITE_DIR]   (SITE_DIR defaults to site)
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

FORBIDDEN_ELEMENTS = {"script", "style"}
STYLESHEET = re.compile(r"^/css/site\.v[0-9]+\.css$")
# Browsers ignore leading whitespace and control characters, and tabs and newlines
# inside the scheme, when they read a URL.
JAVASCRIPT_URL = re.compile(r"^[\x00-\x20]*j\s*a\s*v\s*a\s*s\s*c\s*r\s*i\s*p\s*t\s*:", re.IGNORECASE)


class Markup(HTMLParser):
    """Collects one file's CSP problems and the stylesheets it links."""

    def __init__(self, shown: str) -> None:
        super().__init__(convert_charrefs=True)
        self.shown = shown
        self.problems: list[str] = []
        self.stylesheets: list[tuple[int, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        where = f"{self.shown}:{line}"
        if tag in FORBIDDEN_ELEMENTS:
            self.problems.append(f"{where}: a <{tag}> element, which the CSP blocks")
        for name, value in attrs:
            if name.startswith("on") and len(name) > 2:
                self.problems.append(f"{where}: <{tag} {name}=...>, an event handler, which the CSP blocks")
            elif name == "style":
                self.problems.append(f"{where}: <{tag} style=...>, an inline style, which the CSP blocks")
            elif value and JAVASCRIPT_URL.match(value):
                self.problems.append(f"{where}: <{tag} {name}=...> is a javascript: URL, which the CSP blocks")
        if tag == "link":
            values = dict(attrs)
            if "stylesheet" in (values.get("rel") or "").lower().split():
                self.stylesheets.append((line, (values.get("href") or "").strip()))

    handle_startendtag = handle_starttag


def main() -> int:
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "site").resolve()
    if not site.is_dir():
        print(f"check-markup: {site} is not a folder", file=sys.stderr)
        return 2

    problems: list[str] = []
    linked: dict[str, list[str]] = {}  # stylesheet href -> pages that link it
    files = sorted([*site.rglob("*.html"), *site.rglob("*.svg")])
    for path in files:
        shown = str(path.relative_to(site.parent))
        markup = Markup(shown)
        markup.feed(path.read_text(encoding="utf-8"))
        markup.close()
        problems += markup.problems
        if path.suffix != ".html":
            continue
        if len(markup.stylesheets) != 1:
            problems.append(f"{shown}: links {len(markup.stylesheets)} stylesheets; every page links exactly one")
        for line, href in markup.stylesheets:
            if not STYLESHEET.match(href):
                problems.append(f"{shown}:{line}: stylesheet {href!r} isn't /css/site.vN.css")
            elif not (site / href.lstrip("/")).is_file():
                problems.append(f"{shown}:{line}: stylesheet {href!r} does not exist")
            linked.setdefault(href, []).append(shown)

    if len(linked) > 1:
        versions = "; ".join(f"{href} ({', '.join(pages)})" for href, pages in sorted(linked.items()))
        problems.append(f"pages link different stylesheets, where every page links the same one: {versions}")

    for problem in problems:
        print(f"check-markup: {problem}", file=sys.stderr)
    if problems:
        return 1
    print(f"check-markup: {len(files)} files hold nothing the CSP blocks, and every page links {next(iter(linked))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
