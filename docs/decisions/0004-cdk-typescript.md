# ADR-0004: The infrastructure is a CDK app written in TypeScript

**Status:** Accepted
**Date:** 2026-12-14, in UTC; decided in Phase 0 (T0.3), recorded here
**Refs:** [design §5](../design.md)

## Context

The site's hosting (S3, CloudFront, Route 53, ACM, and the deploy role) is defined with the AWS CDK, which supports several languages.

## Decision

The CDK app in `infra/` is written in TypeScript.
Its checks are the TypeScript build, Jest CDK assertion tests, and `cdk synth`, run on every pull request (REQ-H4 AC1).

## Consequences

The infrastructure and its tests share one language and toolchain, Node, which the site checks already use for their tools.
No reasons beyond the choice itself were recorded in Phase 0.

## Alternatives considered

None were recorded when the decision was made.
