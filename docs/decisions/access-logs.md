---
status: accepted
date: 2026-12-14
area: privacy
scope: repo
---

# Access logs

CloudFront access logs are on, kept for 7 days, and used only to investigate problems, over keeping no logs.
Recent problems can be investigated, and no visitor data outlives a week or feeds analytics.
The cost is a small log bucket.

## Decision

- The logs go to a private, encrypted log bucket in the same account (REQ-P3 AC1).
- A lifecycle rule deletes them after 7 days (REQ-P3 AC2).
- They are never used for visitor analytics (REQ-P3 AC3).
- The retention is revisited after a few months.

## Options considered

- **Logs kept for 7 days (chosen):** enough to investigate a problem, too short to profile visitors.
- **No access logs:** nothing kept about visitors, but nothing to investigate a problem with either.

## Consequences

Problems in the last week can be investigated, and no visitor data outlives that week.
The bucket costs a little to keep.

## History

- 2026-12-14: decided as ADR-0006; [its last text](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0006-access-logs.md).
- 2026-12-19: moved from ADR-0006 to this topic file.
