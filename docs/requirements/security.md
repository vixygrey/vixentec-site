---
area: security
paths: [site/.well-known/, scripts/check-markup.py, scripts/check-security-txt.py]
anchored: false
---

# Security

Requirements for security on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

The site is served only over HTTPS, with strict headers, from an origin no one can reach directly, under a DNS zone that names only what it should.

## Requirements

- **SECURITY-1:** The site MUST redirect HTTP to HTTPS, and serve TLS 1.2 at minimum.
  Check: a CDK assertion test in `infra/`, and a request to the deployed site.
- **SECURITY-2:** The site's responses MUST send HSTS with a `max-age` of at least one year and `includeSubDomains`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-3:** The names in the vixentec.com zone that a browser can visit MUST serve HTTPS, with HTTP-only subdomains removed before launch.
  Check: review of the zone's records against design §4 before launch and when a record is added.
- **SECURITY-4:** The site's responses MUST each carry a strict Content-Security-Policy that allows no scripts, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Frame-Options: DENY` with `frame-ancestors 'none'`, and a restrictive `Permissions-Policy`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-5:** The deployed headers MUST grade A or better on securityheaders.com or an equivalent check.
  Check: the grade, taken after each change to the headers.
- **SECURITY-6:** If markup in `site/` holds anything the CSP would block (a `<script>` or `<style>` element, an `on…=` event-handler attribute, a `style=` attribute, or a `javascript:` URL), the markup check MUST fail.
  Check: the "markup the CSP allows" job runs `scripts/check-markup.py`.
- **SECURITY-7:** The S3 bucket MUST block all public access and be readable only by the CloudFront distribution through Origin Access Control.
  Check: a CDK assertion test in `infra/`.
- **SECURITY-8:** When a client requests an object directly from the S3 endpoint, the bucket MUST return 403.
  Check: a request to the bucket's endpoint after deploy.
- **SECURITY-9:** The CAA records SHOULD allow only Amazon to issue certificates for vixentec.com.
  Check: a CDK assertion test in `infra/`.
- **SECURITY-10:** The mail domain SHOULD publish SPF, DKIM, and DMARC, with `p=quarantine` or stricter once mail is verified.
  Check: a CDK assertion test in `infra/`, and a DNS lookup after deploy.
- **SECURITY-11:** The hosted zone MAY enable DNSSEC.
  Check: the Route 53 console or a DNS lookup after task T5.3.
- **SECURITY-12:** The site MAY serve `/.well-known/security.txt`.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.
- **SECURITY-13:** If `security.txt` breaks RFC 9116, or its `Expires` is less than 30 days or more than 365 days after the run, the security.txt check MUST fail, on every pull request and weekly.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.

## Non-goals

- DNSSEC before the domain move finishes.
- HSTS preload, a later decision.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: SECURITY-1, SECURITY-2, SECURITY-3, SECURITY-4, SECURITY-6, SECURITY-8, SECURITY-9, SECURITY-10, and SECURITY-13 open in the EARS form, because Muniment's requirement-areas asks for it; SECURITY-13's MAY becomes MUST because its check always fails, and SECURITY-12 no longer lists `Contact` and `Expires` as optional, because RFC 9116 and SECURITY-13 require them (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/security.md).
