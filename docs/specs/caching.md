---
spec: caching
type: performance
sources: [VixenTec]
paths: [site/css/, site/index.html, site/404.html, site/resume.html, scripts/check-markup.py, infra/]
anchored: false
---

# Caching

Requirements for how long browsers and CloudFront keep vixentec.com's files, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.

## Purpose

A change to the page shows within minutes, while the files that rarely change are fetched once.
The stylesheet changes its name whenever it changes, so no browser keeps an old one.

## Requirements

- **CACHE-1:** The stylesheet MUST be named `css/site.vN.css`, with `N` a whole number.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis by `scripts/check-markup.py`, which the "markup the CSP allows" job runs.
- **CACHE-2:** The HTML pages in `site/` MUST each link exactly one stylesheet, the same one.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis by `scripts/check-markup.py`, which the "markup the CSP allows" job runs.
- **CACHE-3:** When a pull request changes the stylesheet's content, the pull request MUST raise `N` in its name by one.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: inspection of each pull request that changes `site/css/`.
- **CACHE-4:** The distribution MUST send `Cache-Control: public, max-age=31536000, immutable` with the stylesheet and the fonts.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis of the synthesized template by a CDK assertion test in `infra/`, and a demonstration with `curl -I` on the stylesheet and a font after deploy.
- **CACHE-5:** The distribution MUST send `Cache-Control` with a `max-age` of at most 300 seconds with every other file, HTML and `resume.pdf` included.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis of the synthesized template by a CDK assertion test in `infra/`, and a demonstration with `curl -I` on `/` and `/resume.pdf` after deploy.

## Non-goals

- A build step that names files by their hash.

## Related decisions

- [Static hosting](../decisions/static-hosting.md)

## History

- 2027-01-01: first recorded, from design §5, whose caching rules no requirement held (#74).
