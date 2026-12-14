# ADR-0005: CI/CD from day one: GitHub Actions with OIDC checks every pull request and deploys every merge to main

**Status:** Accepted
**Date:** 2026-12-14, in UTC; decided in Phase 0 (T0.4), recorded here
**Refs:** REQ-H4, [design §7](../design.md)

## Context

The site deploys to AWS, and the repository is public.
Long-lived AWS keys in a repository's secrets, or deploys from a laptop, are hard to audit and easy to leak.

## Decision

- Pull requests run every check, and a merge to `main` deploys, through GitHub Actions (REQ-H4).
- GitHub Actions authenticates to AWS through OIDC; no long-lived AWS keys exist anywhere, GitHub secrets included (REQ-H4 AC3).
- The OIDC provider and deploy role live in a small separate stack, `VixentecCiCd`, deployed once by hand; everything after that ships through CI (design §7).

## Consequences

Every change reaches production the same way, after the same checks, and nothing deploys from a laptop except the one-time `VixentecCiCd` stack.
`main` must stay green and deployable, since a merge deploys.

## Alternatives considered

- **Deploying from a laptop:** quicker to start, but nothing checks what ships, and it needs credentials on the machine.
