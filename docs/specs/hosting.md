---
spec: hosting
paths: [infra/]
anchored: false
---

# Hosting

Requirements for hosting on vixentec.com, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.

## Purpose

The site is static, hosted on AWS with CDK, kept apart from Grey's self-hosted server, and cheap to run.

## Requirements

- **HOSTING-1:** The site MUST be hosted on S3, CloudFront, ACM (us-east-1), and Route 53, defined in AWS CDK in `infra/`.
  Check: `cdk synth`, run in CI on every pull request once `infra/` exists.
- **HOSTING-2:** The site MUST NOT use EC2, containers, or Lambda origins.
  Example: a CloudFront Function and the deploy-time Lambda behind the bucket deployment aren't origins, so they are allowed.
  Check: a CDK assertion test in `infra/`.
- **HOSTING-3:** The site MUST have its own CDK app and stack, sharing no resources with the self-hosted server's stacks.
  Check: review of `infra/`.
- **HOSTING-4:** The files under `site/` MUST NOT name a hostname of the self-hosted server.
  Check: the privacy denylist job (`scripts/check-denylist.sh --all`), which skips with a warning until issue #8 sets the denylist.
- **HOSTING-5:** The vixentec.com zone MUST NOT hold a DNS record that points at the self-hosted server, whichever provider hosts its mail.
  Check: review of the zone when a record changes.
- **HOSTING-6:** `https://www.vixentec.com/*` MUST redirect (301) to the same path on `https://vixentec.com`.
  Check: a request to the deployed site.
- **HOSTING-7:** The site's AWS cost for each full calendar month after the launch month MUST be under $5, excluding domain registration, renewal, and tax.
  Check: the AWS bill, reviewed monthly.
- **HOSTING-8:** When the actual AWS cost in a calendar month reaches $5, the AWS budget MUST email the address in the `BUDGET_ALERT_EMAIL` variable on the GitHub `production` environment.
  Check: a CDK assertion test in `infra/`.
- **HOSTING-9:** When a visitor requests a path that names no object in the bucket, whether S3 answers 403 or 404, the site SHOULD respond with status 404 and the body of `site/404.html`, which links to `/`.
  Check: `scripts/check-links.py` resolves `site/404.html`'s link home, and a request for an unknown path after deploy.
- **HOSTING-10:** The vixentec.com domain MUST be registered with Route 53 Domains, with its hosted zone in Route 53.
  Check: the Route 53 console after the transfer.
- **HOSTING-11:** While the domain moves to Route 53, the Google Workspace mail MUST deliver each message to and from vixentec.com addresses without a bounce.
  The move runs from the first change to the domain's DNS at Namecheap until Route 53 Domains completes the transfer.
  Check: test messages in both directions after turning off DNSSEC at Namecheap, after switching the nameservers, and after the transfer completes.
- **HOSTING-12:** The domain registration MUST have auto-renew on, and privacy protection on its registrant, admin, and tech contacts.
  Check: the Route 53 console after the transfer.
- **HOSTING-13:** The VixenTec systems MUST NOT share a host, an IP address, an AWS account, or a credential with the self-hosted server.
  Check: review of the AWS accounts and hosts when one is added.
- **HOSTING-14:** The CDK stacks MUST retain the vixentec.com hosted zone and the site bucket when either leaves its stack or its stack is deleted.
  Example: `removalPolicy: RETAIN` on both.
  Why: [route53-domain](../decisions/route53-domain.md), since a recreated zone gets new nameservers and mail stops until the registrar is updated.
  Check: analysis of the synthesized template, by a CDK assertion test in `infra/`, showing both resources have the `Retain` deletion policy.
- **HOSTING-15:** The site bucket MUST keep every earlier version of each object it replaces or deletes.
  Why: [static-hosting](../decisions/static-hosting.md), so a bad deploy can be rolled back from the bucket as well as by a revert.
  Check: analysis of the synthesized template, by a CDK assertion test in `infra/`, showing the bucket's versioning is enabled.

## Non-goals

- Server-side code: no EC2, containers, or Lambda origins (HOSTING-2).
- Mail hosting, which stays on Google Workspace at launch.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)
- [Mail](../decisions/mail-on-google-workspace.md)
- [Infrastructure as code](../decisions/cdk-typescript.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: HOSTING-4, HOSTING-5, HOSTING-7, HOSTING-8, HOSTING-9, HOSTING-10, HOSTING-11, and HOSTING-12 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/hosting.md).
- 2026-12-24: HOSTING-5 splits off HOSTING-13; HOSTING-2, HOSTING-4 to HOSTING-9, HOSTING-11, and HOSTING-12 name their values and terms, because each requirement should hold one testable behaviour (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/requirements/hosting.md).
- 2027-01-01: added HOSTING-14 and HOSTING-15, because the design required the zone's and bucket's retention and the bucket's versioning and no requirement did (#74); [the old text](https://github.com/vixygrey/vixentec-site/blob/d27eeb20c4ae30dcfad4965f46b86534d9e5d2e6/docs/specs/hosting.md).
