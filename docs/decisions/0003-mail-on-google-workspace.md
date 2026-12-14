# ADR-0003: Mail stays on Google Workspace at launch, and a later move off Google stays outside the personal cloud

**Status:** Accepted
**Date:** 2026-12-14, in UTC; decided in Phase 0 (T0.2), recorded here
**Refs:** REQ-H2, REQ-S4, [design §6.3](../design.md)

## Context

VixenTec's mail ran on Google Workspace (Gmail) when the site was planned.
Grey plans to leave Google Workspace eventually, and VixenTec and the personal cloud share no hosts, accounts, or credentials (REQ-H2).

## Decision

- Mail stays on Google Workspace at launch.
- A later move off Google never runs on the personal cloud. Design §6.3 weighs a privacy-focused hosted provider against self-hosted mail in a VixenTec-only AWS account, and recommends the hosted provider.
- No record in the vixentec.com zone points at the personal cloud, now or after the move (REQ-H2 AC3).

## Consequences

Launch needs no mail work beyond carrying the Workspace records into Route 53 (ADR-0002).
Leaving Google later is its own project, with the cut-over steps in design §6.3.

## Alternatives considered

- **Self-hosted mail on the personal cloud:** ruled out by the server boundary (REQ-H2).
- **Moving off Google before launch:** more work before the site exists, for no gain at launch.
