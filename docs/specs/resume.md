---
spec: resume
paths: [site/resume.html, site/resume.pdf]
anchored: false
---

# Résumé

Requirements for résumé on vixentec.com, in the format Muniment's [specs](https://github.com/vixygrey/muniment/blob/main/docs/decisions/specs.md) sets out.

## Purpose

A public résumé backs every claim on the page, for hiring managers who want it as a web page or a PDF.
It must not publish more about Grey than a hiring manager needs.

## Requirements

- **RESUME-1:** The site MUST serve a web edition of the résumé at `/resume.html` and a PDF at `/resume.pdf`.
  Check: `scripts/check-links.py` resolves both files from the page.
- **RESUME-2:** The PDF and `site/resume.html` MUST NOT contain a phone number or street address.
  Check: review of both before a change to either is committed.
- **RESUME-3:** The résumé PDF's metadata MUST NOT name an author, hold an edit history (XMP history), or hold a file path.
  Example: the Author and XMP `dc:creator` fields are forbidden; the Producer and Creator tool names are allowed.
  Check: `exiftool site/resume.pdf` shows none of these before it is committed.
- **RESUME-4:** The résumé's copy MUST meet COPY-2 to COPY-4 and COPY-6, as the page's copy does.
  Check: review before each change to the résumé merges.
- **RESUME-5:** The résumé MUST name a past venture only if the pull request that adds it records Grey's approval to publish it.
  Check: review of that pull request.
- **RESUME-6:** When a browser requests `/resume.pdf`, the site MUST answer with `Content-Type: application/pdf` and `Content-Disposition: inline; filename="Grey-Vixfen-Resume.pdf"`.
  Why: [static-hosting](../decisions/static-hosting.md)
  Check: analysis of the synthesized template by a CDK assertion test in `infra/`, and a demonstration with `curl -I` on `/resume.pdf` after deploy.

## Non-goals

- A private or full résumé with contact details beyond the page's own.

## Related decisions

- [Theme on the site](../decisions/theme-on-the-site.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: RESUME-3 opens in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/resume.md).
- 2026-12-24: RESUME-4 splits off RESUME-5; RESUME-2 to RESUME-5 name what they cover, because each requirement should hold one testable behaviour (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/requirements/resume.md).
- 2026-12-25: RESUME-4 cites COPY-2 to COPY-4 and COPY-6, the new IDs of CONTENT-11 to CONTENT-13 and CONTENT-18, and no longer holds the résumé to the page's Experience rule, now COPY-5, because the résumé's Experience section gives scope and results (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/resume.md).
- 2027-01-01: added RESUME-6, because the design set the PDF's headers and no requirement did (#74); [the old text](https://github.com/vixygrey/vixentec-site/blob/d27eeb20c4ae30dcfad4965f46b86534d9e5d2e6/docs/specs/resume.md).
