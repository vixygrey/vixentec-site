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

- **SECURITY-1:** HTTP MUST redirect to HTTPS, with TLS 1.2 at minimum.
  Check: a CDK assertion test in `infra/`, and a request to the deployed site.
- **SECURITY-2:** Responses MUST send HSTS with a `max-age` of at least one year and `includeSubDomains`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-3:** Every name in the vixentec.com zone that a browser can visit MUST serve HTTPS, with HTTP-only subdomains removed before launch.
  Check: review of the zone's records against design §4 before launch and when a record is added.
- **SECURITY-4:** Every response MUST carry a strict Content-Security-Policy that allows no scripts, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Frame-Options: DENY` with `frame-ancestors 'none'`, and a restrictive `Permissions-Policy`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-5:** The deployed headers MUST grade A or better on securityheaders.com or an equivalent check.
  Check: the grade, taken after each change to the headers.
- **SECURITY-6:** CI MUST fail on any markup in `site/` the CSP would block: a `<script>` or `<style>` element, an event-handler attribute, a `style=` attribute, or a `javascript:` URL.
  Check: the "markup the CSP allows" job runs `scripts/check-markup.py`.
- **SECURITY-7:** The S3 bucket MUST block all public access and be readable only by the CloudFront distribution through Origin Access Control.
  Check: a CDK assertion test in `infra/`.
- **SECURITY-8:** Requesting an object directly from the S3 endpoint MUST return 403.
  Check: a request to the bucket's endpoint after deploy.
- **SECURITY-9:** CAA records SHOULD allow only Amazon to issue certificates for vixentec.com.
  Check: a CDK assertion test in `infra/`.
- **SECURITY-10:** SPF, DKIM, and DMARC SHOULD be published for the mail domain, with `p=quarantine` or stricter once mail is verified.
  Check: a CDK assertion test in `infra/`, and a DNS lookup after deploy.
- **SECURITY-11:** The hosted zone MAY enable DNSSEC.
  Check: the Route 53 console or a DNS lookup after task T5.3.
- **SECURITY-12:** `/.well-known/security.txt` MAY list a contact address and an expiry date.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.
- **SECURITY-13:** CI MAY fail when `security.txt` breaks RFC 9116, or when its expiry is less than 30 days or more than a year away, on every pull request and weekly.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.

## Non-goals

- DNSSEC before the domain move finishes.
- HSTS preload, a later decision.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)

## History

- 2026-12-18: first recorded (#66).
