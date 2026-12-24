---
status: accepted
area: delivery
scope: repo
---

# CI/CD

GitHub Actions checks every pull request and deploys every merge to `main`, authenticating to AWS through OIDC, over deploying from a laptop.
Every change reaches production the same way, after the same checks, with no long-lived AWS keys anywhere.
The cost is that `main` must always stay deployable, since a merge deploys.

## Decision

- No long-lived AWS keys exist anywhere, GitHub secrets included (DELIVERY-11).
- The OIDC provider and deploy role live in a small separate stack, `VixentecCiCd`, deployed once by hand; everything after that ships through CI ([design §7](../design.md)).

## Options considered

- **GitHub Actions with OIDC from day one (chosen):** every deploy is checked, and no credentials sit on a machine.
- **Deploying from a laptop:** quicker to start, but nothing checks what ships, and it needs credentials on the machine.

## Consequences

Nothing deploys from a laptop except the one-time `VixentecCiCd` stack.
`main` must stay green and deployable.

## History

- 2026-12-14: first recorded, from [ADR-0005](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0005-ci-cd-with-oidc.md) (#36).
- 2026-12-19: moved from ADR-0005 to this topic file.
- 2026-12-24: the rule on long-lived keys cites DELIVERY-11, because #81 split it out of DELIVERY-3 (#81); [the old text](https://github.com/vixygrey/vixentec-site/blob/e9518e558d7e80b6f0a1b8586871f0dc99a73ed2/docs/decisions/ci-cd-with-oidc.md).
