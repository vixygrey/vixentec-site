---
area: quality
paths: [site/css/, site/]
anchored: false
---

# Quality

Requirements for quality on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

The page is accessible, fast, and previews cleanly when its link is shared.

## Requirements

- **QUALITY-1:** The page MUST meet WCAG 2.1 AA: text contrast of at least 4.5:1, real links and headings, visible focus states, and touch targets of at least 44 px.
  Check: `pnpm check` (html-validate), and a manual accessibility review when the layout or colours change.
- **QUALITY-2:** The page MUST be readable and usable at 390 px wide with no horizontal scrolling.
  Check: manual review at 390 px wide.
- **QUALITY-3:** The page SHOULD weigh under 300 KB in total, not counting the résumé PDF.
  Check: the browser network panel's total after a change to assets.
- **QUALITY-4:** The page SHOULD score 95 or higher for performance and accessibility in Lighthouse on mobile.
  Check: a Lighthouse run after a change to the page.
- **QUALITY-5:** The page SHOULD set its title, description, and Open Graph tags so the link previews cleanly in email and chat clients.
  Check: `scripts/check-links.py` resolves the `og:image`, and a preview in a chat client after a change.

## Non-goals

- A client-side framework or any script, which the CSP forbids.

## Related decisions

- [Theme on the site](../decisions/theme-on-the-site.md)

## History

- 2026-12-18: first recorded (#66).
