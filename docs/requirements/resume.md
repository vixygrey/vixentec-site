---
area: resume
paths: [site/resume.html, site/resume.pdf]
anchored: false
---

# Résumé

Requirements for résumé on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

A public résumé backs every claim on the page, for hiring managers who want it as a web page or a PDF.
It must not publish more about Grey than a hiring manager needs.

## Requirements

- **RESUME-1:** The site MUST serve a web edition of the résumé at `/resume.html` and a PDF at `/resume.pdf`.
  Check: `scripts/check-links.py` resolves both files from the page.
- **RESUME-2:** The PDF MUST NOT contain a phone number or street address.
  Check: review of the PDF's text before it is committed.
- **RESUME-3:** The résumé PDF MUST carry no document metadata: no author, edit history, or file paths.
  Check: `exiftool site/resume.pdf` shows no such metadata before it is committed.
- **RESUME-4:** The résumé MUST be reviewed against the content area's honest-framing requirements, and MUST name past ventures only where they are approved for publication.
  Check: review before each change to the résumé merges.

## Non-goals

- A private or full résumé with contact details beyond the page's own.

## Related decisions

- [Theme on the site](../decisions/theme-on-the-site.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: RESUME-3 opens in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/resume.md).
