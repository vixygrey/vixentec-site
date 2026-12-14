# ADR-0002: vixentec.com moves from Namecheap to Route 53 Domains, with its hosted zone in Route 53

**Status:** Accepted
**Date:** 2026-12-14, in UTC; decided in Phase 0 (T0.1), recorded here
**Refs:** REQ-H7, [design §6.2](../design.md)

## Context

vixentec.com was registered with Namecheap, which also served its DNS, including the Google Workspace mail records.
The site's infrastructure is built with CDK in AWS, and its certificate validates by DNS.

## Decision

- The domain's registration moves to Route 53 Domains, and its hosted zone lives in Route 53 (REQ-H7), managed by CDK with `removalPolicy: RETAIN`.
- The move follows design §6.2: DNS first, then the registration, so mail never stops; DNSSEC off for the move and added later (T5.3).

## Consequences

DNS, the certificate, and the site are managed in one AWS account by the same CDK code.
Every record from Namecheap's Advanced DNS has to be carried over exactly, and the move has to keep Google Workspace mail working throughout (REQ-H7 AC2).
The transfer adds a year of registration, and a domain registered or transferred in the last 60 days can't move yet.

## Alternatives considered

- **Keep the registration and DNS at Namecheap:** no move, but DNS would sit outside the CDK-managed account, and the certificate's DNS validation and the site's records would be managed by hand there.
