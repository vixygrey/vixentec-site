# ADR-0006: CloudFront access logs are on, kept for 7 days, and used only to investigate problems

**Status:** Accepted
**Date:** 2026-12-14, in UTC; decided in Phase 0 (T0.5), recorded here
**Refs:** REQ-P3

## Context

CloudFront can write standard access logs, which help to investigate problems but record visitors' requests.
The site has no analytics, cookies, or local storage.

## Decision

- CloudFront standard access logs go to a private, encrypted log bucket in the same account (REQ-P3 AC1).
- A lifecycle rule deletes them after 7 days (REQ-P3 AC2).
- They are used only to investigate problems, never for visitor analytics (REQ-P3 AC3).
- The retention is revisited after a few months.

## Consequences

Problems in the last week can be investigated, and no visitor data outlives that week.
The bucket costs a little to keep.

## Alternatives considered

- **No access logs:** nothing kept about visitors, but nothing to investigate a problem with either.
