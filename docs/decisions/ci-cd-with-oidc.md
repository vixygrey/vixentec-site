---
status: accepted
date: 2026-12-14
area: delivery
scope: repo
---

# CI/CD

GitHub Actions checks every pull request and deploys every merge to `main`, authenticating to AWS through OIDC, over deploying from a laptop.
Every change reaches production the same way, after the same checks, with no long-lived AWS keys anywhere.
The cost is that `main` must always stay deployable, since a merge deploys.

## Decision

- No long-lived AWS keys exist anywhere, GitHub secrets included (DELIVERY-1 to DELIVERY-8, DELIVERY-3).
- The OIDC provider and deploy role live in a small separate stack, `VixentecCiCd`, deployed once by hand; everything after that ships through CI ([design §7](../design.md)).

## Options considered

- **GitHub Actions with OIDC from day one (chosen):** every deploy is checked, and no credentials sit on a machine.
- **Deploying from a laptop:** quicker to start, but nothing checks what ships, and it needs credentials on the machine.

## Consequences

Nothing deploys from a laptop except the one-time `VixentecCiCd` stack.
`main` must stay green and deployable.

## History

- 2026-12-14: decided as ADR-0005; [its last text](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0005-ci-cd-with-oidc.md).
- 2026-12-19: moved from ADR-0005 to this topic file.
