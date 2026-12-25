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

- **DELIVERY-1:** When a pull request is opened, reopened, or updated, the CI workflow MUST run secret scanning (`gitleaks`), the privacy denylist, every hook in `.pre-commit-config.yaml`, HTML validation of `site/` (html-validate), and a check of every local link.
  Check: the jobs in `check.yml`.
- **DELIVERY-2:** When a change merges to `main`, the deploy workflow MUST deploy infrastructure and content through GitHub Actions with no manual step, such as a required reviewer on the `production` environment.
  Check: the deploy workflow, added with `infra/`.
- **DELIVERY-3:** The GitHub Actions workflows that call AWS MUST authenticate to it through OIDC.
  Check: review of the deploy workflow.
- **DELIVERY-4:** The deploy role's trust policy MUST accept only the subject `repo:vixygrey/vixentec-site:environment:production` with the audience `sts.amazonaws.com`.
  Example: one statement, principal the account's `token.actions.githubusercontent.com` provider, with `StringEquals` on `token.actions.githubusercontent.com:sub` and `token.actions.githubusercontent.com:aud`.
  Check: a CDK assertion test on the `VixentecCiCd` stack's trust policy.
- **DELIVERY-5:** When the deploy workflow deploys, the site's bucket deployment MUST create a CloudFront invalidation for `/*`.
  Check: a CDK assertion test on the bucket deployment's distribution paths.
- **DELIVERY-6:** The workflows MUST pin each `uses:` reference outside this repository to a 40-character commit SHA, and each `docker://` image to its `sha256` digest.
  Check: the "actions pinned to commit SHAs" pre-commit hook runs `scripts/check-action-pins.py`, and the `pre-commit hooks` job runs it on every pull request.
- **DELIVERY-7:** The repository's workflow logs and the files and messages of each commit in its history MUST NOT contain a secret, a real AWS identifier, a phone number, a street address, an email address other than the page's contact address, an `example.com` placeholder, or a `noreply` address in a commit trailer, or a hostname of the self-hosted server.
  Example: a secret is anything `gitleaks` flags with `.gitleaks.toml`; AWS identifiers are account IDs, hosted zone IDs, role ARNs, distribution IDs, and bucket names; `123456789012`, `Z00000000000000000000`, and `E0000000000000` are placeholders.
  Check: the secret scan and privacy denylist jobs, and the pre-commit and pre-push hooks.
- **DELIVERY-8:** When the external-links workflow runs on its Monday schedule or by hand, the workflow MUST request each `http` or `https` URL in `site/` outside `https://vixentec.com` with a GET, without following redirects, with a 20-second timeout and up to 3 attempts.
  Check: `external-links.yml` runs `scripts/check-links.py --external` on a Monday schedule.
- **DELIVERY-9:** The branch protection on `main` MUST require each check DELIVERY-1 and DELIVERY-10 name to pass before a pull request merges.
  Check: review of `main`'s branch protection when a check is added.
- **DELIVERY-10:** When a pull request is opened, reopened, or updated while `infra/` exists, the CI workflow MUST run the TypeScript build, the CDK tests, and `cdk synth`.
  Check: the jobs in `check.yml`, added with `infra/`.
- **DELIVERY-11:** The VixenTec AWS accounts and the repository's GitHub secrets MUST NOT hold a long-lived AWS access key, a root user's key included.
  Check: review of the account's IAM users and the repository's secrets when either changes.
- **DELIVERY-12:** The `production` environment's deployment branch rule MUST allow only `main`.
  Check: review of the environment's settings when they change.
- **DELIVERY-13:** The deploy role MUST be allowed only `sts:AssumeRole` on the CDK bootstrap roles in its own account in us-east-1.
  Example: `arn:aws:iam::123456789012:role/cdk-hnb659fds-*-123456789012-us-east-1`.
  Check: a CDK assertion test on the `VixentecCiCd` stack's role policy.
- **DELIVERY-14:** If an external link answers with anything but a 2xx status, or fails to answer, the external-links workflow MUST open an issue titled "External links are broken or redirected", or comment on the most recently opened issue with that title, listing each failing link and why it failed.
  Check: review of `external-links.yml`.
- **DELIVERY-15:** If every external link answers with a 2xx status while an issue titled "External links are broken or redirected" is open, the external-links workflow MUST close it.
  Check: review of `external-links.yml`.

## Non-goals

- Deploying from a laptop, except `cdk bootstrap` and the one-time `VixentecCiCd` stack.

## Related decisions

- [CI/CD](../decisions/ci-cd-with-oidc.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: DELIVERY-1, DELIVERY-2, DELIVERY-3, DELIVERY-5, DELIVERY-6, DELIVERY-7, and DELIVERY-8 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/delivery.md).
- 2026-12-24: DELIVERY-1 splits off DELIVERY-9 and DELIVERY-10, DELIVERY-3 splits off DELIVERY-11, DELIVERY-4 splits off DELIVERY-12 and DELIVERY-13, and DELIVERY-8 splits off DELIVERY-14 and DELIVERY-15; DELIVERY-1 to DELIVERY-8, DELIVERY-13, and DELIVERY-14 name their values and terms, DELIVERY-6's Check is review, since no hook checks pinning, and the Non-goals add `cdk bootstrap`, because each requirement should hold one testable behaviour (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/requirements/delivery.md).
- 2026-12-25: DELIVERY-6 names how a `docker://` image is pinned, since a Docker image has no commit SHA, and its Check is `scripts/check-action-pins.py`, because a review can miss one reference (#86); [the old text](https://github.com/vixygrey/vixentec-site/blob/e89f8ec273e24710b47366f5a885c12d2a93e5ab/docs/requirements/delivery.md).
