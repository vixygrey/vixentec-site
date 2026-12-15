#!/usr/bin/env python3
"""Check site/.well-known/security.txt against RFC 9116, and that it isn't about to expire.

Fails when the file:
- has a line that is neither a comment, blank, nor a "Field: value" pair;
- names a field RFC 9116 and its IANA registry don't define (often a typo);
- lacks a Contact, or has other than exactly one Expires or more than one
    Preferred-Languages or Canonical;
- gives a web URI that isn't https://, or a Contact that isn't https:, mailto: or tel:;
- has an Expires that isn't an RFC 3339 date-time with a time zone, or that is less
    than 30 days away (renew it), or more than a year away (RFC 9116 recommends less).

A PGP-signed security.txt isn't supported, and fails with a message saying so.
Python 3.11 or later, standard library only.

Usage: scripts/check-security-txt.py [FILE] [--today YYYY-MM-DD]
    FILE defaults to site/.well-known/security.txt; --today is for testing the expiry rules.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit

RENEW_WITHIN = timedelta(days=30)
LONGEST = timedelta(days=365)

# RFC 9116 section 2.5, and CSAF from the IANA "security.txt Fields" registry.
WEB_FIELDS = {"acknowledgments", "canonical", "csaf", "hiring", "policy"}
KNOWN_FIELDS = WEB_FIELDS | {"contact", "encryption", "expires", "preferred-languages"}
AT_MOST_ONCE = {"canonical", "expires", "preferred-languages"}
DISPLAY = {
    "acknowledgments": "Acknowledgments",
    "canonical": "Canonical",
    "contact": "Contact",
    "csaf": "CSAF",
    "encryption": "Encryption",
    "expires": "Expires",
    "hiring": "Hiring",
    "policy": "Policy",
    "preferred-languages": "Preferred-Languages",
}
# RFC 3339's date-time, which Python's fromisoformat accepts along with forms it doesn't.
RFC3339 = re.compile(r"^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$")
FIELD = re.compile(r"^(?P<name>[A-Za-z0-9-]+):[ \t]*(?P<value>.*?)[ \t]*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", nargs="?", default="site/.well-known/security.txt", type=Path)
    parser.add_argument("--today", type=date.fromisoformat, help="the date to check expiry against")
    args = parser.parse_args()

    problems: list[str] = []
    try:
        text = args.file.read_text(encoding="utf-8")
    except OSError as error:
        print(f"check-security-txt: can't read {args.file}: {error.strerror}", file=sys.stderr)
        return 1

    fields: dict[str, list[tuple[int, str]]] = {}
    for number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("-----BEGIN PGP SIGNED MESSAGE-----"):
            problems.append(f"line {number}: a PGP-signed security.txt isn't supported by this check")
            break
        if not line.strip() or line.startswith("#"):
            continue
        match = FIELD.match(line)
        if not match or not match["value"]:
            problems.append(f"line {number}: {line!r} is not a 'Field: value' line")
            continue
        name = match["name"].lower()
        if name not in KNOWN_FIELDS:
            problems.append(f"line {number}: {match['name']!r} is not a security.txt field")
            continue
        fields.setdefault(name, []).append((number, match["value"]))

    if "contact" not in fields:
        problems.append("there is no Contact field, which RFC 9116 requires")
    if "expires" not in fields:
        problems.append("there is no Expires field, which RFC 9116 requires")
    for name in sorted(AT_MOST_ONCE & fields.keys()):
        if len(fields[name]) > 1:
            lines = ", ".join(str(number) for number, _ in fields[name])
            problems.append(f"lines {lines}: {DISPLAY[name]} may appear only once")

    for name in sorted(WEB_FIELDS & fields.keys()):
        for number, value in fields[name]:
            if urlsplit(value).scheme != "https" or not urlsplit(value).netloc:
                problems.append(f"line {number}: {DISPLAY[name]} {value!r} must be an https:// URI")
    for number, value in fields.get("contact", []):
        parts = urlsplit(value)
        if parts.scheme not in {"https", "mailto", "tel"} or (parts.scheme == "https" and not parts.netloc):
            problems.append(f"line {number}: Contact {value!r} must be an https:, mailto: or tel: URI")

    for number, value in fields.get("expires", [])[:1]:
        try:
            expires = datetime.fromisoformat(value) if RFC3339.match(value) else None
        except ValueError:
            expires = None
        if expires is None:
            problems.append(f"line {number}: Expires {value!r} is not an RFC 3339 date-time with a time zone")
            continue
        now = (
            datetime.combine(args.today, datetime.min.time(), tzinfo=UTC)
            if args.today
            else datetime.now(UTC)
        )
        left = expires - now
        if left < RENEW_WITHIN:
            when = "expired" if left <= timedelta(0) else f"expires in {left.days} day(s)"
            problems.append(
                f"line {number}: it {when}, on {expires:%Y-%m-%d}; renew it, keeping Expires under a year ahead"
            )
        elif left > LONGEST:
            problems.append(
                f"line {number}: Expires {expires:%Y-%m-%d} is more than a year away; RFC 9116 recommends less"
            )

    for problem in problems:
        print(f"check-security-txt: {args.file}: {problem}", file=sys.stderr)
    if problems:
        return 1
    expires_on = fields["expires"][0][1]
    print(f"check-security-txt: {args.file} is well-formed and expires {expires_on}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
