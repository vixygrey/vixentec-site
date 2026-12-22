---
area: privacy
paths: [site/, site/fonts/]
anchored: false
---

# Privacy

Requirements for privacy on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

Visitors are not tracked, their requests go only to vixentec.com, and what the logs keep about them is short-lived and used only to investigate problems.

## Requirements

- **PRIVACY-1:** The site MUST NOT use analytics, tracking pixels, cookies, or local storage.
  Check: `scripts/check-markup.py` refuses any script, and the CSP blocks any the markup check misses.
- **PRIVACY-2:** The site MUST NOT show a cookie banner, because it sets no cookies.
  Check: review of `site/`.
- **PRIVACY-3:** When a browser loads the page, the page MUST make requests only to `vixentec.com`, with fonts self-hosted.
  Check: `scripts/check-links.py` resolves every asset inside `site/`, and the browser network panel shows no other origin.
- **PRIVACY-4:** The site's Content-Security-Policy MUST enforce the single origin (SECURITY-4).
  Check: the deployed response headers, checked after each infrastructure change.
- **PRIVACY-5:** The CloudFront distribution MUST write its standard access logs to a private, encrypted log bucket in the same account.
  Check: a CDK assertion test in `infra/`, added with the logging stack.
- **PRIVACY-6:** The log bucket MUST have a lifecycle rule that deletes log objects after 7 days.
  Check: a CDK assertion test in `infra/`, added with the logging stack.
- **PRIVACY-7:** The logs MUST be used only to investigate problems, never for visitor analytics.
  Check: no workflow or tool reads the log bucket except to investigate a reported problem.

## Non-goals

- Visitor analytics of any kind.

## Related decisions

- [Access logs](../decisions/access-logs.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: PRIVACY-3, PRIVACY-5, and PRIVACY-6 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/privacy.md).
