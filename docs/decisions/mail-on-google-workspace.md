---
status: accepted
area: hosting
scope: repo
---

# Mail

Mail stays on Google Workspace at launch, and any later move off Google stays outside the personal cloud, over moving before launch or self-hosting it there.
Launch needs no mail work, and the self-hosted server stays separate from the site.
The cost is that leaving Google later is its own project.

## Decision

- A later move off Google never runs on the personal cloud. [#130](https://github.com/vixygrey/vixentec-site/issues/130) weighs a privacy-focused hosted provider against self-hosted mail in a VixenTec-only AWS account, and recommends the hosted provider.
- No record in the vixentec.com zone points at the personal cloud, now or after the move (HOSTING-5).

## Options considered

- **Workspace at launch, a move later outside the personal cloud (chosen):** no mail work before the site exists, and the server boundary holds.
- **Self-hosted mail on the personal cloud:** ruled out by the server boundary (HOSTING-3 to HOSTING-5).
- **Moving off Google before launch:** more work before the site exists, for no gain at launch.

## Consequences

Launch needs no mail work beyond carrying the Workspace records into Route 53 ([route53-domain](route53-domain.md)).
Leaving Google later follows the cut-over steps in [#130](https://github.com/vixygrey/vixentec-site/issues/130).

## History

- 2026-12-14: first recorded, from [ADR-0003](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0003-mail-on-google-workspace.md) (#36).
- 2026-12-19: moved from ADR-0003 to this topic file.
