---
status: accepted
area: hosting
scope: repo
---

# Domain registration and DNS

vixentec.com's registration moves from Namecheap to Route 53 Domains, and its hosted zone lives in Route 53, managed by CDK, over keeping both at Namecheap.
DNS, the certificate's validation, and the site then live in one AWS account under the same code.
The cost is carrying every record over exactly without interrupting mail, and a year's transfer fee.

## Decision

- The hosted zone is managed by CDK with `removalPolicy: RETAIN` (HOSTING-10 to HOSTING-12).
- The move follows [design §6.2](../design.md): DNS first, then the registration, so mail never stops; DNSSEC is off for the move and added later ([#129](https://github.com/vixygrey/vixentec-site/issues/129)).

## Options considered

- **Route 53 for registration and DNS (chosen):** one account and one codebase for DNS, the certificate, and the site.
- **Keep the registration and DNS at Namecheap:** no move, but the certificate's DNS validation and the site's records would be managed by hand outside the CDK-managed account.

## Consequences

Every record from Namecheap's Advanced DNS has to be carried over exactly, and the move has to keep Google Workspace mail working throughout (HOSTING-11).
A domain registered or transferred in the last 60 days can't move yet.

## History

- 2026-12-14: first recorded, from [ADR-0002](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0002-route53-domain.md) (#36).
- 2026-12-19: moved from ADR-0002 to this topic file.
