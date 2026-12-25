---
area: dns
paths: [infra/]
anchored: false
---

# DNS and mail

Requirements for the vixentec.com zone and the records its mail relies on, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out.

## Purpose

The vixentec.com zone names only what it should: every web name it holds answers over HTTPS, its CAA record leaves certificates to Amazon, and its SPF, DKIM, and DMARC records work toward no one else sending mail as the domain.
How the site itself is served is in [security](security.md) and [hosting](hosting.md).

## Requirements

- **DNS-1:** If an A, AAAA, or CNAME name in the vixentec.com zone answers HTTP, the name MUST also answer HTTPS with a certificate that covers the name, is unexpired, and chains to a trusted root.
  Check: a request over HTTPS to each such name before launch and when a record is added.
- **DNS-2:** The vixentec.com zone SHOULD hold the CAA record `0 issue "amazon.com"`, and no other `issue` or `issuewild` record anywhere in the zone.
  Check: a CDK assertion test in `infra/`.
- **DNS-3:** The vixentec.com zone SHOULD publish SPF, DKIM, and DMARC records for its mail.
  Example: SPF `v=spf1 include:_spf.google.com ~all`, DKIM at `google._domainkey`, and DMARC at `_dmarc`, starting at `p=none`.
  Check: a CDK assertion test that the zone holds TXT records at the apex, at `google._domainkey`, and at `_dmarc`, and a DNS lookup after deploy.
- **DNS-4:** When Route 53 Domains has completed the transfer, the hosted zone MAY enable DNSSEC.
  Check: `dig vixentec.com DS` returns a record once DNSSEC is enabled.
- **DNS-5:** When DMARC aggregate reports for 14 days in a row, each day with at least one report, show no message from Google Workspace failing DMARC, the DMARC record SHOULD set `p=quarantine`.
  Check: Grey's inspection of those reports, then a DNS lookup after deploy.

## Non-goals

- DNSSEC before Route 53 Domains completes the transfer.
- Choosing where mail goes; [mail-on-google-workspace](../decisions/mail-on-google-workspace.md) does.

## Related decisions

- [Domain registration and DNS](../decisions/route53-domain.md)
- [Mail on Google Workspace](../decisions/mail-on-google-workspace.md)

## History

- 2026-12-25: first recorded, from SECURITY-3, SECURITY-9 to SECURITY-11, and SECURITY-17 in [security](security.md), which it split from; after the cold read, the Purpose says what the SHOULD records work toward, DNS-1 says what a valid certificate is, DNS-3's Check names the records, and DNS-4 waits for the transfer (#85).
