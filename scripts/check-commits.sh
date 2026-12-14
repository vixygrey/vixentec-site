#!/usr/bin/env bash
# Push-time checks on the commits being pushed (the pre-push hook, which `jj push`
# runs): each commit's message against Conventional Commits and the denylist, and
# each commit's changed files, as that commit has them, against the denylist. A
# term added in one commit and removed in a later one is still refused, because
# both commits are pushed. jj never runs the commit-msg hook, so this is where a
# jj user's messages are checked.
#
# Usage:
#   check-commits.sh FROM..TO   the commits in the range
#   check-commits.sh ..         every tracked file (pre-commit passes no range when
#                               it runs on every file, as on a branch's first push)
set -euo pipefail

range="${1:-}"
if [[ "$range" != *..* ]]; then
  echo "usage: check-commits.sh FROM..TO" >&2
  exit 2
fi

here="$(cd "$(dirname "$0")" && pwd)"
cd "$(git rev-parse --show-toplevel)"

if [[ "$range" == ".." ]]; then
  exec "$here/check-denylist.sh" --all
fi

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
status=0

while IFS= read -r commit; do
  short="${commit:0:12}"

  git log -1 --format='%B' "$commit" >"$work/message"
  if ! "$here/check-commit-msg.sh" "$work/message"; then
    echo "check-commits: commit $short: its message failed the check above." >&2
    status=1
  fi

  paths=()
  while IFS= read -r -d '' f; do
    mkdir -p "$work/$short/$(dirname -- "$f")"
    git show "$commit:$f" >"$work/$short/$f"
    paths+=("$work/$short/$f")
  done < <(git diff-tree -z --no-commit-id --name-only -r --root --diff-filter=ACMR "$commit")
  if [[ ${#paths[@]} -gt 0 ]] && ! "$here/check-denylist.sh" "${paths[@]}"; then
    echo "check-commits: commit $short: its files failed the check above." >&2
    status=1
  fi
done < <(git rev-list --reverse "$range")

exit "$status"
