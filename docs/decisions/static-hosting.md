---
status: proposed
area: hosting
scope: repo
---

# Static hosting

The site is plain files in a private, encrypted, versioned S3 bucket behind CloudFront, cached by file name rather than by invalidation alone, over a server or a hosting platform.
Nothing runs that needs patching, and a change shows within minutes without a build step.
The cost is renaming the stylesheet by hand on every change.

## Decision

- The bucket is reachable only through CloudFront, encrypted with S3-managed keys, refuses requests without TLS, and keeps earlier object versions (SECURITY-7, SECURITY-18, SECURITY-19, HOSTING-15).
- The stylesheet carries its version in its name, so it and the fonts are cached for a year, and everything else for at most five minutes (CACHE-1 to CACHE-5).
- The résumé PDF opens in the browser under a fixed file name (RESUME-6).

## Options considered

- **Files in S3 behind CloudFront (chosen):** no compute to patch, and pennies a month.
- **A server or container:** something to patch and watch, for a page that needs no code.
- **A hosting platform such as GitHub Pages:** no control over the response headers the CSP needs.

## Consequences

- Any CSS change renames the stylesheet and updates every page's link in the same pull request.
- A bad deploy rolls back by a revert, with the bucket's versions as a backstop.

## History

- 2027-01-01: first recorded (#74).
