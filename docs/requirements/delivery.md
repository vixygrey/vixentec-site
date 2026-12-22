---
area: delivery
paths: [.github/workflows/, scripts/, .pre-commit-config.yaml]
anchored: false
---

# Delivery

Requirements for delivery on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

Every change is checked on its pull request and deployed by its merge, with no long-lived credentials, from a public repository that never leaks what it must not.

## Requirements

- **DELIVERY-1:** The CI workflow MUST run, on every pull request, secret scanning (`gitleaks`), the privacy denylist, the pre-commit hooks, the TypeScript build, CDK tests, `cdk synth`, HTML validation, and a check of every local link, and a failing check MUST block the merge.
  Check: the jobs in `check.yml`, required on `main`; the TypeScript, CDK, and synth jobs are added with `infra/`.
- **DELIVERY-2:** When a change merges to `main`, the deploy workflow MUST deploy infrastructure and content through GitHub Actions with no manual step.
  Check: the deploy workflow, added with `infra/`.
- **DELIVERY-3:** The GitHub Actions workflows MUST authenticate to AWS through OIDC, and long-lived AWS keys MUST NOT exist anywhere, GitHub secrets included.
  Check: review of the deploy workflow and the repository's secrets.
- **DELIVERY-4:** The deploy role MUST be assumable only by this repository's `production` environment, which only `main` may deploy to, and MUST allow only what the CDK deployment needs.
  Check: a CDK assertion test on the `VixentecCiCd` stack's trust policy.
- **DELIVERY-5:** When content deploys, the deploy workflow MUST invalidate the CloudFront cache, so a new `resume.pdf` is served within minutes of merging.
  Check: the deploy workflow's invalidation step.
- **DELIVERY-6:** The workflows MUST pin each third-party action to a full commit SHA.
  Check: the "Lint GitHub Actions workflow files" pre-commit hook.
- **DELIVERY-7:** The repository's commits and its workflow logs MUST NOT contain a secret, an AWS account identifier, a personal contact detail beyond the page's own, or a self-hosted server hostname.
  Check: the secret scan and privacy denylist jobs, and the pre-commit and pre-push hooks.
- **DELIVERY-8:** The external-links workflow MUST run weekly, request every external link without following redirects, open an issue or comment on the open one when a link fails or redirects, and close it once every link resolves.
  Check: `external-links.yml` runs `scripts/check-links.py --external`.

## Non-goals

- Deploying from a laptop, except the one-time `VixentecCiCd` stack.

## Related decisions

- [CI/CD](../decisions/ci-cd-with-oidc.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: DELIVERY-1, DELIVERY-2, DELIVERY-3, DELIVERY-5, DELIVERY-6, DELIVERY-7, and DELIVERY-8 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/delivery.md).
