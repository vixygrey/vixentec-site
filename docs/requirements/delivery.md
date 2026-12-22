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

- **DELIVERY-1:** Every pull request MUST run secret scanning (`gitleaks`), the privacy denylist, the pre-commit hooks, the TypeScript build, CDK tests, `cdk synth`, HTML validation, and a check of every local link, and a failing check MUST block the merge.
  Check: the jobs in `check.yml`, required on `main`; the TypeScript, CDK, and synth jobs are added with `infra/`.
- **DELIVERY-2:** A merge to `main` MUST deploy infrastructure and content through GitHub Actions with no manual step.
  Check: the deploy workflow, added with `infra/`.
- **DELIVERY-3:** GitHub Actions MUST authenticate to AWS through OIDC, and no long-lived AWS keys MAY exist anywhere, GitHub secrets included.
  Check: review of the deploy workflow and the repository's secrets.
- **DELIVERY-4:** The deploy role MUST be assumable only by this repository's `production` environment, which only `main` may deploy to, and MUST allow only what the CDK deployment needs.
  Check: a CDK assertion test on the `VixentecCiCd` stack's trust policy.
- **DELIVERY-5:** A content deploy MUST invalidate the CloudFront cache, so a new `resume.pdf` is served within minutes of merging.
  Check: the deploy workflow's invalidation step.
- **DELIVERY-6:** Third-party actions MUST be pinned to a full commit SHA.
  Check: the "Lint GitHub Actions workflow files" pre-commit hook.
- **DELIVERY-7:** No secret, AWS account identifier, personal contact detail beyond the page's own, or self-hosted server hostname MAY be committed or printed in a workflow log.
  Check: the secret scan and privacy denylist jobs, and the pre-commit and pre-push hooks.
- **DELIVERY-8:** A weekly workflow MUST request every external link without following redirects, open an issue or comment on the open one when a link fails or redirects, and close it once every link resolves.
  Check: `external-links.yml` runs `scripts/check-links.py --external`.

## Non-goals

- Deploying from a laptop, except the one-time `VixentecCiCd` stack.

## Related decisions

- [CI/CD](../decisions/ci-cd-with-oidc.md)

## History

- 2026-12-18: first recorded (#66).
