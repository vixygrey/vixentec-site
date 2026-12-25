---
area: copy-integrity
paths: [site/index.html, site/404.html, site/resume.html]
anchored: false
---

# Copy integrity

Requirements for the honesty of the copy on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

Every word on the page is something Grey can defend in an interview.
Here, the page is the home page, `site/index.html`.
These requirements say what the copy may claim, which figures it may hold, and which acronyms it must explain.
What the page shows is in [content](content.md), and the résumé's copy meets these requirements too, under [RESUME-4](resume.md).

## Requirements

- **COPY-1:** The page's visible text MUST NOT hold a number, in digits or words and years included, that `site/resume.html` lacks; digits within a name, such as S3, are not numbers.
  Check: review against `site/resume.html` when either changes.
- **COPY-2:** The copy MUST describe AWS as recent work, never as long-standing expertise.
  Example: "Moving to AWS" and "fresh blooms in Rust and AWS" pass; "years of AWS experience" and "AWS expert" fail.
  Check: review of copy changes against COPY-2 to COPY-6.
- **COPY-3:** The copy MUST spell out or explain each acronym, such as IONM or EEG, in the sentence where it first appears in each of `site/index.html`, `site/404.html`, and `site/resume.html`, except those COPY-6 lists.
  Example: "intraoperative neuromonitoring (IONM)" passes; "IONM" alone, the first time it appears, fails.
  Check: review of copy changes against COPY-2 to COPY-6.
- **COPY-4:** The page MUST NOT carry testimonials, client logos, or invented metrics.
  Check: review of copy changes against COPY-2 to COPY-6.
- **COPY-5:** The page's Experience section MUST state only roles, scope, and dates.
  Example: "CIO, responsible for IT and compliance, 2015 to 2026" passes; "cut costs by a third" fails.
  Check: review of copy changes against COPY-2 to COPY-6.
- **COPY-6:** The copy MAY leave ADR, AI, AWS, CDK, CIO, CTO, DNS, HIPAA, HTML, IT, KPI, LLC, MCP, PDF, S3, and SOC unexpanded, because their readers know them.
  Check: review of copy changes against COPY-2 to COPY-6.

## Non-goals

- Setting the voice or the theme's words; [.assets/BRAND.md](../../.assets/BRAND.md) and [theme-on-the-site](../decisions/theme-on-the-site.md) do.

## Related decisions

- [Headline wording](../decisions/headline-wording.md)

## History

- 2026-12-25: first recorded, from CONTENT-10 to CONTENT-14 and CONTENT-18 in [content](content.md), which it split from; after the cold read, the Purpose says which page "the page" is, COPY-1 says digits within a name are not numbers, COPY-3 names its documents and gives an example, and COPY-5 names the page's Experience section (#85).
