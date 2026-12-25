#!/usr/bin/env python3
"""Check that every action a workflow uses is pinned (DELIVERY-6).

Each `uses:` in .github/workflows/*.yml and *.yaml must be one of:
- a local action or workflow in this repository, `./path`;
- an action or reusable workflow from another repository, pinned to a full commit SHA,
    `owner/repo[/path]@<40 lowercase hex>`, which can't move the way a tag or branch can;
- a Docker image, pinned to its digest, `docker://image@sha256:<64 lowercase hex>`.

A line holding a `uses:` key that this can't read as one of these fails too, so a
reference the check doesn't understand is never passed. Comments are skipped.

It reads the files only, with no network, so it runs as a pre-commit hook. Whether a SHA
is the commit its `# vX` comment names is Dependabot's to keep true, not this check's.

Python 3.11 or later, standard library only.

Usage: scripts/check-action-pins.py [WORKFLOW_DIR]   (defaults to .github/workflows)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# A `uses:` key, as a step's first key (`- uses:`) or a later one, with its value
# bare or quoted, and an optional trailing comment.
USES = re.compile(r"""^\s*(?:-\s+)?uses\s*:\s*(?P<q>['"]?)(?P<ref>[^'"#\s]+)(?P=q)\s*(?:#.*)?$""")
# Any line that starts with a `uses:` key, read or not.
USES_KEY = re.compile(r"^\s*(?:-\s+)?['\"]?uses['\"]?\s*:")
LOCAL = re.compile(r"^\./\S*$")
REMOTE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[^@\s]+)?@[0-9a-f]{40}$")
DOCKER = re.compile(r"^docker://[^@\s]+@sha256:[0-9a-f]{64}$")


def problems(path: Path, shown: str) -> list[str]:
    """Each unpinned or unreadable `uses:` in one workflow file."""
    found = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.lstrip().startswith("#") or not USES_KEY.match(line):
            continue
        match = USES.match(line)
        where = f"{shown}:{number}"
        if not match:
            found.append(f"{where}: can't read this `uses:` line: {line.strip()}")
            continue
        ref = match.group("ref")
        if LOCAL.match(ref) or REMOTE.match(ref) or DOCKER.match(ref):
            continue
        if ref.startswith("docker://"):
            found.append(f"{where}: {ref} isn't pinned to a sha256 digest (docker://image@sha256:<64 hex>)")
        else:
            found.append(f"{where}: {ref} isn't pinned to a full commit SHA (owner/repo@<40 hex>)")
    return found


def main(argv: list[str]) -> int:
    directory = Path(argv[1]) if len(argv) > 1 else Path(".github/workflows")
    if not directory.is_dir():
        print(f"check-action-pins: {directory} is not a directory", file=sys.stderr)
        return 2
    files = sorted([*directory.glob("*.yml"), *directory.glob("*.yaml")])
    found = [problem for path in files for problem in problems(path, path.as_posix())]
    for problem in found:
        print(problem, file=sys.stderr)
    if found:
        print(
            f"check-action-pins: {len(found)} reference(s) aren't pinned; pin each to the commit"
            " its release tag names, with the tag in a comment, as the other workflows do.",
            file=sys.stderr,
        )
        return 1
    print(f"check-action-pins: every `uses:` in {len(files)} workflow file(s) is pinned.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
