#!/usr/bin/env python3
"""Check that every local link and asset in site/ resolves, or, with --external, that
every external link does.

Reads every href, src and srcset in site/**/*.html, every <meta content> that is a URL,
and every url() and @import in site/**/*.css. Each local reference must name a file
inside site/, and each #fragment must name an id (or an <a name>) on the page it points
at. A root-relative path starts at site/, and a path ending in / means that folder's
index.html. A link to the site's own origin (SITE_ORIGIN) names its own files too, so
https://vixentec.com/og.png is checked as site/og.png.

With --external, it requests every other http: and https: link instead, without
following redirects, and fails on anything but a 2xx: a redirect usually means the page
moved, as a renamed repository does. Network errors, 429s and 5xxs are retried twice.
Outside sites fail for reasons unrelated to a change, so this runs weekly, not on pull
requests (#22). --report FILE also writes the result as Markdown, for an issue.

Python 3.11 or later, standard library only.

Usage: scripts/check-links.py [SITE_DIR] [--external [--report FILE]]
    SITE_DIR defaults to site. Exit status: 0 every link resolves, 1 some don't, 2 usage.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from email.message import Message
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

# The origin the site is served from. Links to it name files in site/.
SITE_ORIGIN = ("https", "vixentec.com")
URL_ATTRIBUTES = {"href", "src"}
ABSOLUTE_URL = re.compile(r"^https?://", re.IGNORECASE)
CSS_URL = re.compile(r"""url\(\s*(?P<q>["']?)(?P<url>.*?)(?P=q)\s*\)""")
CSS_IMPORT = re.compile(r"""@import\s+(?P<q>["'])(?P<url>.*?)(?P=q)""")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)

USER_AGENT = "vixentec-site link check (+https://github.com/vixygrey/vixentec-site)"
TIMEOUT_SECONDS = 20
ATTEMPTS = 3
LONGEST_WAIT_SECONDS = 60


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
            elif tag == "meta" and name == "content" and ABSOLUTE_URL.match(value.strip()):
                self.references.append((line, name, value.strip()))
            elif name == "srcset":
                for candidate in value.split(","):
                    url = candidate.strip().split()[0] if candidate.strip() else ""
                    if url:
                        self.references.append((line, name, url))

    handle_startendtag = handle_starttag


def is_own(url: str) -> bool:
    """True for a URL on the site's own origin, which names a file in site/."""
    parts = urlsplit(url)
    return (parts.scheme.lower(), (parts.hostname or "")) == SITE_ORIGIN and parts.port is None


def is_external(url: str) -> bool:
    """True for a URL with a scheme (https:, mailto:, data:, ...) or a network host that
    isn't the site's own origin."""
    parts = urlsplit(url)
    return bool(parts.scheme or parts.netloc) and not is_own(url)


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


def collect(site: Path) -> tuple[dict[Path, Page], list[tuple[Path, str, str]]]:
    """Every HTML page in site/, and every reference in its HTML and CSS, as
    (file that references it, where it is, url)."""
    pages: dict[Path, Page] = {}
    references: list[tuple[Path, str, str]] = []
    for html in sorted(site.rglob("*.html")):
        page = Page()
        page.feed(html.read_text(encoding="utf-8"))
        page.close()
        pages[html.resolve()] = page
        shown = html.relative_to(site.parent)
        for line, attribute, url in page.references:
            references.append((html.resolve(), f"{shown}:{line} {attribute}", url))

    for css in sorted(site.rglob("*.css")):
        shown = css.relative_to(site.parent)
        text = CSS_COMMENT.sub(lambda m: "\n" * m.group().count("\n"), css.read_text(encoding="utf-8"))
        for pattern in (CSS_URL, CSS_IMPORT):
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                references.append((css.resolve(), f"{shown}:{line}", match.group("url").strip()))
    return pages, references


def check_local(site: Path, pages: dict[Path, Page], references: list[tuple[Path, str, str]]) -> int:
    problems: list[str] = []
    for source, where, url in references:
        if not url or is_external(url):
            continue
        parts = urlsplit(url)
        # A link to the site's own origin is root-relative, and "https://vixentec.com" alone
        # is its home page.
        path = (parts.path or "/") if is_own(url) else parts.path
        target = resolve(site, source, path)
        shown = target.relative_to(site.parent) if target.is_relative_to(site.parent) else target
        if not target.is_relative_to(site):
            problems.append(f"{where}: {url!r} points outside {site.name}/ ({shown})")
        elif not target.is_file():
            problems.append(f"{where}: {url!r} names {shown}, which does not exist")
        elif parts.fragment and target.suffix == ".html":
            fragment = unquote(parts.fragment)
            if fragment not in pages[target].anchors:
                problems.append(f"{where}: {url!r} names #{fragment}, which {shown} has no id for")

    for problem in problems:
        print(f"check-links: {problem}", file=sys.stderr)
    if problems:
        print(f"check-links: {len(problems)} broken local link(s) in {site.name}/", file=sys.stderr)
        return 1
    print(f"check-links: every local link and asset in {site.name}/ resolves ({len(pages)} pages)")
    return 0


class NoRedirects(urllib.request.HTTPRedirectHandler):
    """Reports a redirect as the response it is, instead of following it."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirects)


def wait_for(headers: Message | None, attempt: int) -> float:
    """How long to wait before trying again: Retry-After when given in seconds, else a
    growing pause."""
    retry_after = headers.get("Retry-After", "") if headers else ""
    seconds = float(retry_after) if retry_after.isdigit() else 5.0 * attempt
    return min(seconds, LONGEST_WAIT_SECONDS)


def request(url: str) -> str | None:
    """None when the URL answers 2xx, else what is wrong with it."""
    parts = urlsplit(url)
    target = urlunsplit((parts.scheme, parts.netloc, parts.path or "/", parts.query, ""))
    problem = ""
    for attempt in range(1, ATTEMPTS + 1):
        req = urllib.request.Request(target, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
        headers: Message | None = None
        try:
            with OPENER.open(req, timeout=TIMEOUT_SECONDS):
                return None
        except urllib.error.HTTPError as error:
            headers = error.headers
            if 300 <= error.code < 400:
                return f"redirects ({error.code}) to {error.headers.get('Location', 'nowhere it says')}"
            problem = f"returns {error.code} {error.reason}"
            if error.code != 429 and error.code < 500:
                return problem
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            reason = getattr(error, "reason", error)
            problem = f"can't be reached: {reason}"
        if attempt < ATTEMPTS:
            time.sleep(wait_for(headers, attempt))
    return f"{problem} (after {ATTEMPTS} attempts)"


def check_external(site: Path, references: list[tuple[Path, str, str]], report: Path | None) -> int:
    found: dict[str, list[str]] = {}
    for _, where, url in references:
        if is_external(url) and urlsplit(url).scheme.lower() in {"http", "https"}:
            found.setdefault(url, []).append(where)

    broken = [(url, wheres, problem) for url, wheres in found.items() if (problem := request(url))]
    for url, wheres, problem in broken:
        print(f"check-links: {url} {problem} (linked from {', '.join(wheres)})", file=sys.stderr)

    if broken:
        summary = f"{len(broken)} of {len(found)} external link(s) in {site.name}/ are broken or redirected"
        lines = [f"{summary}:", ""] + [
            f"- <{url}> {problem}, linked from {', '.join(f'`{w}`' for w in wheres)}."
            for url, wheres, problem in broken
        ]
        lines += ["", "Update or remove each link; a redirect usually means the page moved."]
    else:
        summary = f"every external link in {site.name}/ resolves ({len(found)} checked)"
        lines = [f"Every external link in `{site.name}/` resolves ({len(found)} checked)."]
    if report:
        report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"check-links: {summary}", file=sys.stderr if broken else sys.stdout)
    return 1 if broken else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", nargs="?", default="site", type=Path)
    parser.add_argument("--external", action="store_true", help="check external links instead")
    parser.add_argument("--report", type=Path, help="with --external, also write the result as Markdown")
    args = parser.parse_args()
    if args.report and not args.external:
        parser.error("--report goes with --external")

    site = args.site.resolve()
    if not site.is_dir():
        print(f"check-links: {site} is not a folder", file=sys.stderr)
        return 2
    pages, references = collect(site)
    if args.external:
        return check_external(site, references, args.report)
    return check_local(site, pages, references)


if __name__ == "__main__":
    sys.exit(main())
