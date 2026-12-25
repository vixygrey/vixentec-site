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
The rules for that copy are in [copy-integrity](copy-integrity.md).

## Requirements

- **CONTENT-1:** The page MUST show Grey's name and the VixenTec name in its header, and the headline "Blooded in healthcare IT. Fresh blooms in Rust and AWS." in its hero.
  Check: review of the header and hero in `site/index.html`.
- **CONTENT-2:** The headline MUST be the page's only `<h1>`.
  Check: review of `site/index.html` shows one `<h1>`.
- **CONTENT-3:** The hero MUST present a hiring path (the résumé) and a VixenTec path (start a conversation) as two cards of equal width that share one CSS class.
  Check: manual review at 1280 and 390 px wide.
- **CONTENT-4:** The hiring card MUST link to `/resume.pdf`, and the VixenTec card MUST link to `#contact`.
  Check: `scripts/check-links.py` resolves both links, and review shows their targets.
- **CONTENT-5:** The page MUST feature Malefica, Briarcrypt, Wychhollow, and Hexward, each with one sentence on what it shows and a link to its repository under `https://github.com/vixygrey/`.
  Check: review of the Selected work section, and the weekly external link check resolves each link.
- **CONTENT-6:** The description on each project card MUST match the status the repository's README states.
  Example: a project whose README says it is in design is labelled design stage.
  Check: review against each repository's README when the card or the README changes.
- **CONTENT-7:** The project cards MUST NOT name or link a hostname of the self-hosted server.
  Check: the privacy denylist job (`scripts/check-denylist.sh --all`), which skips with a warning until task T1.12 sets the denylist.
- **CONTENT-8:** The page MUST list VixenTec's services for healthcare and other regulated industries (Fractional CIO/CTO, Platform modernization, Moving to AWS, and AI transformation), with a callout that Grey takes adjacent work.
  Example: "Outside healthcare, too. I take on other work in my wheelhouse, especially AI transformation, platform architecture and developer tooling."
  Check: review of the Services section.
- **CONTENT-9:** The page MUST summarize VixenTec LLC (2026 to now) and US Monitoring (2015 to 2026, ending as CIO).
  Check: review of the Experience section.
- **CONTENT-15:** The contact section MUST offer a `mailto:` link to a vixentec.com address and a link to `https://github.com/vixygrey`.
  Check: review of the Contact section.
- **CONTENT-16:** While the viewport is 1280×720 or 390×844, the page MUST show Grey's name, the VixenTec name, and the headline wholly inside the viewport before any scrolling.
  Check: manual review at both viewport sizes before a change to the hero merges.
- **CONTENT-17:** The two path cards MUST sit side by side at 1280 px wide, and stack at 390 px wide; widths between are unconstrained.
  Check: manual review at 1280 and 390 px wide.
- **CONTENT-19:** The page MUST NOT link LinkedIn or a social site other than GitHub, or carry a contact form.
  Example: X, Mastodon, Bluesky, Facebook, Instagram, YouTube, and Threads are social sites.
  Check: review of the page for a `<form>` element or a social link.

## Non-goals

- A blog, a newsletter, comments, a contact form, or pages beyond the home page, the résumé, and the 404.
- A CMS or a client-side framework.

## Related decisions

- [Headline wording](../decisions/headline-wording.md)
- [Theme on the site](../decisions/theme-on-the-site.md)

## History

- 2026-12-18: first recorded (#66).
- 2026-12-22: CONTENT-6, CONTENT-7, CONTENT-10, CONTENT-14, and CONTENT-15 open in the EARS form, because Muniment's requirement-areas asks for it (#80); [the old text](https://github.com/vixygrey/vixentec-site/blob/68fa3c92a74a755833d5b25e02c6887cb50874ff/docs/requirements/content.md).
- 2026-12-24: CONTENT-1 splits off CONTENT-16, CONTENT-3 splits off CONTENT-17, CONTENT-12 splits off CONTENT-18, and CONTENT-15 splits off CONTENT-19; CONTENT-1, CONTENT-3 to CONTENT-8, CONTENT-10 to CONTENT-14, and CONTENT-18 name their values, terms, or examples, and their Checks name what they check, because each requirement should hold one testable behaviour (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-10, now COPY-1, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-11, now COPY-2, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-12, now COPY-3, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-13, now COPY-4, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-14, now COPY-5, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: retired CONTENT-18, now COPY-6, because the copy-integrity requirements split into [copy-integrity](copy-integrity.md) (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
- 2026-12-25: the Purpose points to [copy-integrity](copy-integrity.md) for the copy rules (#85); [the old text](https://github.com/vixygrey/vixentec-site/blob/379e14bb480a2aa035efea78b514eb2ead6b4723/docs/requirements/content.md).
