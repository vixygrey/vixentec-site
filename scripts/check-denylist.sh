#!/usr/bin/env bash
# Fail if any file contains a term from the private denylist: the self-hosted
# server's hostnames, IPs and domains, and any other private strings (HOSTING-3 to HOSTING-5).
#
# The denylist is never committed. It comes from, in order:
#   1. $PRIVACY_DENYLIST            newline-separated terms (CI: repo secret)
#   2. .git/info/privacy-denylist   one term per line, # for comments (local)
#
# Usage:
#   check-denylist.sh [FILE...]      check the given files (pre-commit passes staged files)
#   check-denylist.sh --all          check every tracked file (CI)
#   check-denylist.sh --message FILE check a commit message (commit-msg hook)
#
# Output names files and line numbers only, never the matched term, because
# CI logs on a public repo are public.
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
local_list="$(git rev-parse --git-path info/privacy-denylist)"

terms_file="$(mktemp)"
trap 'rm -f "$terms_file"' EXIT

if [[ -n "${PRIVACY_DENYLIST:-}" ]]; then
  printf '%s\n' "$PRIVACY_DENYLIST" >"$terms_file"
elif [[ -f "$local_list" ]]; then
  cp "$local_list" "$terms_file"
else
  if [[ "${CI:-}" == "true" ]]; then
    # Unset until the private server's domain exists (tasks T1.12), and never
    # available to pull requests from forks. Skip loudly, never silently.
    echo "::warning title=Privacy denylist skipped::PRIVACY_DENYLIST is not set, so tracked files were not checked for private server terms. Set the repository secret once the server's domain exists."
    exit 0
  fi
  echo "check-denylist: no denylist found at $local_list; skipping. Run scripts/install-hooks.sh." >&2
  exit 0
fi

# Strip comments, blank lines and surrounding whitespace.
sed -i.bak -e 's/#.*$//' -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//' -e '/^$/d' "$terms_file"
rm -f "$terms_file.bak"

if [[ ! -s "$terms_file" ]]; then
  echo "check-denylist: denylist is empty; add the server's hostnames to it." >&2
  [[ "${CI:-}" == "true" ]] && exit 1
  exit 0
fi

files=()
case "${1:-}" in
  --all)
    while IFS= read -r -d '' f; do files+=("$f"); done < <(git -C "$repo_root" ls-files -z)
    cd "$repo_root"
    ;;
  --message)
    files=("$2")
    ;;
  *)
    files=("$@")
    ;;
esac

[[ ${#files[@]} -eq 0 ]] && exit 0

# -I skips binary files; PDFs are checked separately with exiftool (RESUME-1 to RESUME-4).
# grep exits 0 on a match, 1 on none, 2 on error.
status=0
matches="$(grep -H -I -n -i -F -f "$terms_file" -- "${files[@]}")" || status=$?

case "$status" in
  0)
    echo "check-denylist: private terms found (term hidden):" >&2
    while IFS= read -r line; do
      file="${line%%:*}"
      rest="${line#*:}"
      echo "  $file:${rest%%:*}" >&2
    done <<<"$matches"
    exit 1
    ;;
  1) exit 0 ;;
  *)
    echo "check-denylist: grep failed (exit $status)." >&2
    exit "$status"
    ;;
esac
