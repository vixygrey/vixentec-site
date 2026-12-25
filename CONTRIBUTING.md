# Contributing to VixenTec

Thank you for helping.
This page is the short version for people; [AGENTS.md](AGENTS.md) has the full rules, which apply to people and agents alike.

## This repository is public

Nothing committed, written in a commit message, or written in a pull request may identify VixenTec's AWS account or the separate self-hosted server: no secrets, account or zone IDs, role ARNs, bucket names, server hostnames, or personal contact details.
AGENTS.md's "Public repository privacy and the server boundary" lists every rule.

Set up once per clone, before your first commit:

1. `scripts/install-hooks.sh`, which installs the hooks and creates the local privacy denylist. They run file hygiene, gitleaks, shellcheck, actionlint, the action-pin check, the denylist, and the commit-message check before each commit and on every commit you push.
2. `mise trust && mise install && pnpm install`, for the site checks.

## Before you start

- Read the [README](README.md), then the decision records in [docs/decisions/](docs/decisions/): they say why the site works the way it does.
- Every change starts with an issue. Use the form that fits: **Grievance** (bug report), **Petition** (feature request), or **Writ** (planned work).
- Report security problems privately, through [private vulnerability reporting](https://github.com/vixygrey/vixentec-site/security/advisories/new), never in a public issue; [SECURITY.md](SECURITY.md) says what to expect.

## Making a change

1. Agree on the approach in the issue when the change involves a design choice.
2. Branch from the latest `main` as `<type>/<issue-number>-<short-slug>`, for example `docs/15-install-guide`.
3. Make atomic [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), each signed and with a `Refs: #N` footer. AGENTS.md gives the command for each step, and the hooks to install first.
4. Run `pre-commit run --all-files`, which includes `pnpm check` when the site changed, and open a pull request that closes the issue. Tick its Privacy box only once nothing in it identifies the account or the server.
5. Once every required check passes on a branch that is up to date with `main`, the maintainer lands it with a merge commit.
   Your commits land unchanged, with your signatures, and GitHub signs the merge commit.
   Keep the branch current by rebasing it, never by merging `main` into it.

A change to a design decision starts with a new decision record, never an edit to an accepted one.
