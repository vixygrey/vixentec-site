---
spec: security
paths: [site/.well-known/, scripts/check-markup.py, scripts/check-security-txt.py, infra/]
anchored: false
---

# Security

Requirements for security on vixentec.com, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.

## Purpose

The site is served only over HTTPS, with strict headers, from an origin no one can reach directly.
The vixentec.com zone and its mail records are in [dns](dns.md).

## Requirements

- **SECURITY-1:** When a browser requests an `http://` URL on `vixentec.com` or `www.vixentec.com`, the distribution MUST answer with a 301 redirect to the same URL over `https://`.
  Check: a CDK assertion test in `infra/`, and a request to the deployed site.
- **SECURITY-2:** The distribution's responses from the bucket and its error pages MUST send HSTS with a `max-age` of at least 31536000 seconds (one year) and `includeSubDomains`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-4:** The distribution's responses from the bucket and its error pages MUST each carry a Content-Security-Policy with `default-src 'none'`, no `script-src`, `style-src`, `font-src`, and `img-src` of `'self'` only, and `frame-ancestors 'none'`.
  Example: `default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-5:** The deployed headers MUST grade A or better on securityheaders.com.
  Check: the grade, taken after each change to the headers.
- **SECURITY-6:** If markup in `site/` holds one of these, which the CSP would block: a `<script>` or `<style>` element, an `on…=` event-handler attribute, a `style=` attribute, or a `javascript:` URL, the markup check MUST fail.
  Check: the "markup the CSP allows" job runs `scripts/check-markup.py`.
- **SECURITY-7:** The site bucket MUST be readable only by the CloudFront distribution, through Origin Access Control in its policy, with all public access blocked.
  Check: a CDK assertion test in `infra/`.
- **SECURITY-8:** When an unauthenticated client sends a GET for `index.html` to the site bucket's S3 REST endpoint, the bucket MUST return 403.
  Check: a request to the bucket's endpoint after deploy.
- **SECURITY-12:** The site MAY serve `/.well-known/security.txt`.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.
- **SECURITY-13:** If `security.txt` breaks RFC 9116, or its `Expires` is less than 30 days or more than 365 days after the run, the security.txt check MUST fail, on every pull request and weekly.
  Check: the "security.txt" job runs `scripts/check-security-txt.py`.
- **SECURITY-14:** The distribution MUST use the CloudFront security policy `TLSv1.2_2021`.
  Check: a CDK assertion test in `infra/`, and a request to the deployed site.
- **SECURITY-15:** The distribution's responses from the bucket and its error pages MUST each carry `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, and `X-Frame-Options: DENY`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-16:** The distribution's responses from the bucket and its error pages MUST each carry a `Permissions-Policy` that sets at least `camera`, `microphone`, `geolocation`, `payment`, and `usb` to `()`.
  Check: a CDK assertion test in `infra/`, and the deployed response headers.
- **SECURITY-18:** The site bucket MUST encrypt every object at rest with S3-managed keys (SSE-S3).
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis of the synthesized template, by a CDK assertion test in `infra/`, of the bucket's encryption.
- **SECURITY-19:** If a request to the site bucket does not use TLS, the bucket policy MUST deny it.
  Example: a statement denying `s3:*` where `aws:SecureTransport` is `false`, as CDK's `enforceSSL` writes.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis of the synthesized template, by a CDK assertion test in `infra/`, of the bucket policy.

## Non-goals

- HSTS preload, a later decision.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: SECURITY-1, SECURITY-2, SECURITY-3, SECURITY-4, SECURITY-6, SECURITY-8, SECURITY-9, SECURITY-10, and SECURITY-13 open in the EARS form, because Muniment's requirement-areas asks for it; SECURITY-13's MAY becomes MUST because its check always fails, and SECURITY-12 no longer lists `Contact` and `Expires` as optional, because RFC 9116 and SECURITY-13 require them (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/security.md).
- 2026-12-24: SECURITY-1 splits off SECURITY-14, SECURITY-4 splits off SECURITY-15 and SECURITY-16, and SECURITY-10 splits off SECURITY-17; SECURITY-1 to SECURITY-11 name their values and terms, the Non-goals name when the domain move ends, and `paths` adds `infra/`, because each requirement should hold one testable behaviour (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/requirements/security.md).
- 2026-12-25: retired SECURITY-3, now DNS-1, because the DNS and mail requirements split into [dns](dns.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2026-12-25: retired SECURITY-9, now DNS-2, because the DNS and mail requirements split into [dns](dns.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2026-12-25: retired SECURITY-10, now DNS-3, because the DNS and mail requirements split into [dns](dns.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2026-12-25: retired SECURITY-11, now DNS-4, because the DNS and mail requirements split into [dns](dns.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2026-12-25: retired SECURITY-17, now DNS-5, because the DNS and mail requirements split into [dns](dns.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2026-12-25: the Purpose points to [dns](dns.md) for the zone, and the DNSSEC non-goal moves there with DNS-4 (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/security.md).
- 2027-01-01: added SECURITY-18 and SECURITY-19, because the design required the bucket's encryption and TLS and no requirement did (#74); [the old text](https://github.com/vixygrey/vixentec-site/blob/d27eeb20c4ae30dcfad4965f46b86534d9e5d2e6/docs/specs/security.md).
