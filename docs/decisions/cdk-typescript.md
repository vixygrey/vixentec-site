---
status: accepted
date: 2026-12-14
area: hosting
scope: repo
---

# Infrastructure as code

The infrastructure is a CDK app in `infra/`, written in TypeScript and checked on every pull request.
The infrastructure and its tests share one language and the Node toolchain the site's checks already use.
No alternatives were recorded when this was decided.

## Decision

The checks are the TypeScript build, Jest CDK assertion tests, and `cdk synth`, run on every pull request (REQ-H4 AC1).

## Options considered

- **CDK in TypeScript (chosen):** one language and toolchain for the infrastructure, its tests, and the site's checks; no other option was recorded in Phase 0.

## Consequences

The infrastructure and its tests share one language and toolchain, Node, which the site checks already use for their tools.
No reasons beyond the choice itself were recorded in Phase 0.

## History

- 2026-12-14: decided as ADR-0004; [its last text](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0004-cdk-typescript.md).
- 2026-12-19: moved from ADR-0004 to this topic file.
