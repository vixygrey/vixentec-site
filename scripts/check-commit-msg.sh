#!/usr/bin/env bash
# commit-msg hook: enforce Conventional Commits (AGENTS.md, "Conventional Commits") and keep
# private terms out of commit messages.
set -euo pipefail

msg_file="$1"
subject="$(grep -v '^#' "$msg_file" | head -n 1)"

# Let git's own generated subjects through.
if [[ "$subject" =~ ^(Merge|Revert|fixup!|squash!|amend!)\  ]]; then
  :
else
  pattern='^(feat|fix|sec|docs|refactor|test|build|ci|chore|perf|revert)(\([a-z0-9._-]+\))?!?: [^ ].{0,99}$'
  if ! [[ "$subject" =~ $pattern ]]; then
    cat >&2 <<EOF
commit-msg: subject must follow Conventional Commits:
  <type>(<scope>): <imperative summary>
  types: feat fix sec docs refactor test build ci chore perf revert; 100 characters max
got:
  $subject
EOF
    exit 1
  fi
fi

exec "$(dirname "$0")/check-denylist.sh" --message "$msg_file"
