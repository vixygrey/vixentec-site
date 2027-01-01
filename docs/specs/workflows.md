---
spec: workflows
type: security
sources: [VixenTec]
paths: [.github/workflows/, .pre-commit-config.yaml]
anchored: false
---

# Workflows

Requirements for what the repository's GitHub Actions workflows and hooks may run and hold, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.

## Purpose

The repository is public, and a merge to `main` deploys.
Code from a pull request never runs with the repository's secrets or the power to deploy, and every tool the hooks run is fixed to a reviewed commit.
How changes are checked and deployed is in [delivery](delivery.md).

## Requirements

- **WORKFLOW-1:** The workflows MUST NOT use the `pull_request_target` trigger.
  Why: [ci-cd-with-oidc](../decisions/ci-cd-with-oidc.md)
  Check: inspection of `.github/workflows/` when a workflow changes.
- **WORKFLOW-2:** The workflows MUST grant `id-token: write` only to the deploy job.
  Why: [ci-cd-with-oidc](../decisions/ci-cd-with-oidc.md)
  Check: inspection of `.github/workflows/` when a workflow changes.
- **WORKFLOW-3:** The repository MUST require a maintainer's approval before a workflow runs for a pull request from an outside contributor.
  Why: [ci-cd-with-oidc](../decisions/ci-cd-with-oidc.md)
  Check: inspection of the repository's Actions settings when they change.
- **WORKFLOW-4:** `.pre-commit-config.yaml` MUST pin each repository's `rev` to a 40-character commit SHA.
  Example: `rev: 3e8a8703264a2f4a69428a0aa4dcb512790b2c8c # frozen: v6.0.0`.
  Why: Muniment's [ci](https://github.com/vixygrey/muniment/blob/main/docs/decisions/ci.md), which pins actions the same way.
  Check: inspection of `.pre-commit-config.yaml` when it changes.

## Non-goals

- The checks each workflow runs; [delivery](delivery.md) sets those.

## Related decisions

- [CI/CD](../decisions/ci-cd-with-oidc.md)

## History

- 2027-01-01: first recorded, from design §7, whose workflow rules no requirement held (#74).
