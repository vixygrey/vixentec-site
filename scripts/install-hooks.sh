#!/usr/bin/env bash
# Install this repo's git hooks (pre-commit, commit-msg, and pre-push) and create the
# local privacy denylist. Run once per clone before committing.
set -euo pipefail

for tool in pre-commit gitleaks; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "install-hooks: '$tool' is not installed (macOS: brew install $tool)." >&2
    exit 1
  fi
done

cd "$(git rev-parse --show-toplevel)"
pre-commit install --install-hooks

denylist="$(git rev-parse --git-path info/privacy-denylist)"
if [[ ! -f "$denylist" ]]; then
  mkdir -p "$(dirname "$denylist")"
  cat >"$denylist" <<'EOF'
# Private terms that must never appear in this repo (HOSTING-3 to HOSTING-5).
# One per line, matched case-insensitively. This file lives in .git/info
# and is never committed. Keep it in sync with the PRIVACY_DENYLIST
# repository secret used by CI.
#
# Add the self-hosted server's hostnames, domains and IPs below.
EOF
  chmod 600 "$denylist"
  echo "install-hooks: created $denylist; add the server's hostnames to it."
fi

echo "install-hooks: done."
