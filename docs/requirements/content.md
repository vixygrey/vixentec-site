---
area: content
paths: [site/index.html, site/img/]
anchored: false
---

# Page content

Requirements for page content on vixentec.com, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

The page is the professional link for job applications and the front door for VixenTec's consulting work.
It says who Grey is, offers a hiring path and a VixenTec path, and shows selected work, services, and experience, in copy Grey can defend in an interview.

## Requirements

- **CONTENT-1:** The page MUST open with Grey's name, the VixenTec name, and the headline "Blooded in healthcare IT. Fresh blooms in Rust and AWS.", all visible without scrolling at 1280×720 and 390×844.
  Check: manual review at both viewport sizes before a change to the hero merges.
- **CONTENT-2:** The headline MUST be the page's only `<h1>`.
  Check: review of `site/index.html` shows one `<h1>`.
- **CONTENT-3:** The hero MUST present a hiring path (the résumé) and a VixenTec path (start a conversation) with equal visual weight, side by side on desktop and stacked on phone.
  Check: manual review at 1280 and 390 px wide.
- **CONTENT-4:** The hiring card MUST link to `/resume.pdf`, and the VixenTec card MUST link to the contact section.
  Check: `scripts/check-links.py` resolves both links, and review shows their targets.
- **CONTENT-5:** The page MUST feature Malefica, Briarcrypt, Wychhollow, and Hexward, each with one sentence on what it shows and a link to GitHub.
  Check: review of the Selected work section, and the weekly external link check resolves each link.
- **CONTENT-6:** The description on each project card MUST match the repository's current state, for example labelling a project still in design as design stage.
  Check: review against each repository when the card or the repository changes.
- **CONTENT-7:** The project cards MUST NOT name or link a hostname of the self-hosted server.
  Check: the privacy denylist job (`scripts/check-denylist.sh --all`).
- **CONTENT-8:** The page MUST list VixenTec's services for healthcare and other regulated industries (Fractional CIO/CTO, Platform modernization, Moving to AWS, and AI transformation), with a callout that Grey takes adjacent work.
  Check: review of the Services section.
- **CONTENT-9:** The page MUST summarize VixenTec LLC (2026 to now) and US Monitoring (2015 to 2026, ending as CIO).
  Check: review of the Experience section.
- **CONTENT-10:** The figures on the page MUST each also appear on Grey's résumé.
  Check: review against `site/resume.html` when either changes.
- **CONTENT-11:** The copy MUST describe AWS as recent work, never as long-standing expertise.
  Check: review of copy changes against the copy-integrity rules in AGENTS.md.
- **CONTENT-12:** The copy MUST NOT use unexplained acronyms such as IONM or EEG; MCP, ADR, and HIPAA MAY stay unexpanded, because their readers know them.
  Check: review of copy changes against the copy-integrity rules in AGENTS.md.
- **CONTENT-13:** The page MUST NOT carry invented metrics, testimonials, or client logos.
  Check: review of copy changes against the copy-integrity rules in AGENTS.md.
- **CONTENT-14:** The experience copy MUST stick to roles, scope, and dates.
  Check: review of copy changes against the copy-integrity rules in AGENTS.md.
- **CONTENT-15:** The page MUST offer contact by email at a vixentec.com address and by GitHub, with no LinkedIn, social links, or contact form.
  Check: review of the Contact section, and `scripts/check-markup.py` refuses any script a form would need.

## Non-goals

- A blog, a newsletter, comments, a contact form, or pages beyond the home page, the résumé, and the 404.
- A CMS or a client-side framework.

## Related decisions

- [Headline wording](../decisions/headline-wording.md)
- [Theme on the site](../decisions/theme-on-the-site.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: CONTENT-6, CONTENT-7, CONTENT-10, CONTENT-14, and CONTENT-15 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/content.md).
