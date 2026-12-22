---
area: hosting
paths: [infra/]
anchored: false
---

# Hosting

Requirements for hosting on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

The site is static, hosted on AWS with CDK, kept apart from Grey's self-hosted server, and cheap to run.

## Requirements

- **HOSTING-1:** The site MUST be hosted on S3, CloudFront, ACM (us-east-1), and Route 53, defined in AWS CDK in `infra/`.
  Check: `cdk synth`, run in CI on every pull request once `infra/` exists.
- **HOSTING-2:** The site MUST NOT use EC2, containers, or Lambda origins.
  Check: a CDK assertion test in `infra/`.
- **HOSTING-3:** The site MUST have its own CDK app and stack, sharing no resources with the self-hosted server's stacks.
  Check: review of `infra/`.
- **HOSTING-4:** Site content MUST NOT mention the self-hosted server's hostnames.
  Check: the privacy denylist job (`scripts/check-denylist.sh --all`).
- **HOSTING-5:** No DNS record in the vixentec.com zone MAY point at Grey's personal cloud, now or after mail leaves Google Workspace, and VixenTec and the personal cloud MUST share no hosts, IPs, AWS accounts, or credentials.
  Check: review of the zone and the AWS accounts when a record or account changes.
- **HOSTING-6:** `https://www.vixentec.com/*` MUST redirect (301) to `https://vixentec.com/*`.
  Check: a request to the deployed site.
- **HOSTING-7:** Expected steady-state cost MUST be under $5 a month.
  Check: the AWS bill, reviewed monthly.
- **HOSTING-8:** An AWS Budgets alert MUST email Grey at $5 a month.
  Check: a CDK assertion test in `infra/`.
- **HOSTING-9:** Unknown paths SHOULD return the styled 404 page with a link home, not an S3 XML error.
  Check: `scripts/check-links.py` resolves `site/404.html`'s link home, and a request for an unknown path after deploy.
- **HOSTING-10:** vixentec.com MUST be registered with Route 53 Domains, with its hosted zone in Route 53.
  Check: the Route 53 console after the transfer.
- **HOSTING-11:** Google Workspace mail MUST keep working throughout the domain move, with no lost or bounced mail.
  Check: test messages in both directions at each step of design §6.2.
- **HOSTING-12:** Domain privacy protection and auto-renew MUST be on.
  Check: the Route 53 console after the transfer.

## Non-goals

- Server-side code: no EC2, containers, or Lambda origins.
- Mail hosting, which stays on Google Workspace at launch.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)
- [Mail](../decisions/mail-on-google-workspace.md)
- [Infrastructure as code](../decisions/cdk-typescript.md)

## History

- 2026-12-18: first recorded (#66).
