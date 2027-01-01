# Specs

The site's requirements, one spec per file, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.
Each requirement has an ID such as `CONTENT-1`, says MUST, SHOULD, or MAY, and names the `Check:` that proves it.
The site has no test runner outside the CDK assertion tests in `infra/`, so every requirement is proved by a check script, a CI job, a CDK assertion test once `infra/` exists, or a manual review, and no spec is anchored.

## Specs

| Spec | Prefix | Requirements | Decisions |
| :--- | :--- | ---: | :--- |
| [Page content](content.md) | `CONTENT` | 13 | [headline-wording](../decisions/headline-wording.md), [theme-on-the-site](../decisions/theme-on-the-site.md) |
| [Copy integrity](copy-integrity.md) | `COPY` | 6 | [headline-wording](../decisions/headline-wording.md) |
| [Résumé](resume.md) | `RESUME` | 6 | [theme-on-the-site](../decisions/theme-on-the-site.md), [static-hosting](../decisions/static-hosting.md) |
| [Privacy](privacy.md) | `PRIVACY` | 7 | [access-logs](../decisions/access-logs.md) |
| [Security](security.md) | `SECURITY` | 14 | [route53-domain](../decisions/route53-domain.md), [static-hosting](../decisions/static-hosting.md) |
| [DNS and mail](dns.md) | `DNS` | 5 | [route53-domain](../decisions/route53-domain.md), [mail-on-google-workspace](../decisions/mail-on-google-workspace.md) |
| [Hosting](hosting.md) | `HOSTING` | 15 | [route53-domain](../decisions/route53-domain.md), [mail-on-google-workspace](../decisions/mail-on-google-workspace.md), [cdk-typescript](../decisions/cdk-typescript.md), [static-hosting](../decisions/static-hosting.md) |
| [Caching](caching.md) | `CACHE` | 5 | [static-hosting](../decisions/static-hosting.md) |
| [Delivery](delivery.md) | `DELIVERY` | 15 | [ci-cd-with-oidc](../decisions/ci-cd-with-oidc.md) |
| [Workflows](workflows.md) | `WORKFLOW` | 4 | [ci-cd-with-oidc](../decisions/ci-cd-with-oidc.md) |
| [Quality](quality.md) | `QUALITY` | 5 | [theme-on-the-site](../decisions/theme-on-the-site.md) |

The site serves no blog, contact form, newsletter, analytics, comments, CMS, client-side framework, or server-side code, and no pages beyond the home page, the résumé, and the 404; each spec's Non-goals say which of these it rules out.

## Terms

- **The self-hosted server:** Grey's personal cloud, a separate server with its own hostnames, IP addresses, and domains, which VixenTec shares nothing with.
- **Launch:** the first deploy that serves the site at `https://vixentec.com`.
- **The VixenTec systems:** VixenTec's AWS accounts, this GitHub repository, the vixentec.com zone, and VixenTec's mail.

## Former IDs

`docs/requirements.md` numbered requirements as `REQ-C1` with acceptance criteria `AC1`, and its priorities M, S, and C are now MUST, SHOULD, and MAY.
Its [last text](https://github.com/vixygrey/vixentec-site/blob/31ba50ac8f677a7028cda173ac13ac74a2f0ef3d/docs/requirements.md) is kept in the history.
A requirement's own statement joined its first criterion where they said the same thing.

| Former ID | Now |
| :--- | :--- |
| REQ-C1 | CONTENT-1 to CONTENT-2, CONTENT-16 |
| REQ-C1 AC1 | CONTENT-1, CONTENT-16 |
| REQ-C1 AC2 | CONTENT-2 |
| REQ-C2 | CONTENT-3 to CONTENT-4, CONTENT-17 |
| REQ-C2 AC1 | CONTENT-3, CONTENT-17 |
| REQ-C2 AC2 | CONTENT-4 |
| REQ-C3 | CONTENT-5 to CONTENT-7 |
| REQ-C3 AC1 | CONTENT-6 |
| REQ-C3 AC2 | CONTENT-7 |
| REQ-C4 | CONTENT-8 |
| REQ-C5 | CONTENT-9, COPY-1 |
| REQ-C5 AC1 | COPY-1 |
| REQ-C6 | COPY-2 to COPY-6 |
| REQ-C6 AC1 | COPY-2 |
| REQ-C6 AC2 | COPY-3, COPY-6 |
| REQ-C6 AC3 | COPY-4 |
| REQ-C6 AC4 | COPY-5 |
| REQ-C7 | CONTENT-15, CONTENT-19 |
| REQ-C8 | RESUME-1 to RESUME-5 |
| REQ-C8 AC1 | RESUME-2 |
| REQ-C8 AC2 | RESUME-3 |
| REQ-C8 AC3 | RESUME-4 to RESUME-5 |
| REQ-P1 | PRIVACY-1 to PRIVACY-2 |
| REQ-P1 AC1 | PRIVACY-1 |
| REQ-P1 AC2 | PRIVACY-2 |
| REQ-P2 | PRIVACY-3 to PRIVACY-4 |
| REQ-P2 AC1 | PRIVACY-3 |
| REQ-P2 AC2 | PRIVACY-4 |
| REQ-P3 | PRIVACY-5 to PRIVACY-7 |
| REQ-P3 AC1 | PRIVACY-5 |
| REQ-P3 AC2 | PRIVACY-6 |
| REQ-P3 AC3 | PRIVACY-7 |
| REQ-S1 | SECURITY-1 to SECURITY-2, SECURITY-14, DNS-1 |
| REQ-S1 AC1 | SECURITY-1, SECURITY-14 |
| REQ-S1 AC2 | SECURITY-2 |
| REQ-S1 AC3 | DNS-1 |
| REQ-S2 | SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16 |
| REQ-S2 AC1 | SECURITY-5 |
| REQ-S2 AC2 | SECURITY-6 |
| REQ-S3 | SECURITY-7 to SECURITY-8 |
| REQ-S3 AC1 | SECURITY-7 |
| REQ-S3 AC2 | SECURITY-8 |
| REQ-S4 | DNS-2 to DNS-5 |
| REQ-S4 AC1 | DNS-2 |
| REQ-S4 AC2 | DNS-3, DNS-5 |
| REQ-S4 C | DNS-4 |
| REQ-S5 | SECURITY-12 to SECURITY-13 |
| REQ-S5 AC1 | SECURITY-12 |
| REQ-S5 AC2 | SECURITY-13 |
| REQ-H1 | HOSTING-1 to HOSTING-2 |
| REQ-H1 AC1 | HOSTING-1 |
| REQ-H1 AC2 | HOSTING-2 |
| REQ-H2 | HOSTING-3 to HOSTING-5, HOSTING-13 |
| REQ-H2 AC1 | HOSTING-3 |
| REQ-H2 AC2 | HOSTING-4 |
| REQ-H2 AC3 | HOSTING-5, HOSTING-13 |
| REQ-H3 | HOSTING-6 |
| REQ-H3 AC1 | HOSTING-6 |
| REQ-H4 | DELIVERY-1 to DELIVERY-15 |
| REQ-H4 AC1 | DELIVERY-1, DELIVERY-9 to DELIVERY-10 |
| REQ-H4 AC2 | DELIVERY-2 |
| REQ-H4 AC3 | DELIVERY-3, DELIVERY-11 |
| REQ-H4 AC4 | DELIVERY-4, DELIVERY-12 to DELIVERY-13 |
| REQ-H4 AC5 | DELIVERY-5 |
| REQ-H4 AC6 | DELIVERY-6 |
| REQ-H4 AC7 | DELIVERY-7 |
| REQ-H4 AC8 | DELIVERY-8, DELIVERY-14 to DELIVERY-15 |
| REQ-H5 | HOSTING-7 to HOSTING-8 |
| REQ-H5 AC1 | HOSTING-7 |
| REQ-H5 AC2 | HOSTING-8 |
| REQ-H6 | HOSTING-9 |
| REQ-H6 AC1 | HOSTING-9 |
| REQ-H7 | HOSTING-10 to HOSTING-12 |
| REQ-H7 AC1 | HOSTING-10 |
| REQ-H7 AC2 | HOSTING-11 |
| REQ-H7 AC3 | HOSTING-12 |
| REQ-Q1 | QUALITY-1 to QUALITY-2 |
| REQ-Q1 AC1 | QUALITY-1 |
| REQ-Q1 AC2 | QUALITY-2 |
| REQ-Q2 | QUALITY-3 to QUALITY-4 |
| REQ-Q2 AC1 | QUALITY-3 |
| REQ-Q2 AC2 | QUALITY-4 |
| REQ-Q3 | QUALITY-5 |
| REQ-Q3 AC1 | QUALITY-5 |
