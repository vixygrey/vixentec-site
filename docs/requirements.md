# Requirements

Each requirement has an ID, a statement, and acceptance criteria (AC). Priority: **M** = must for launch, **S** = should, **C** = could, later.

## 1. Content

### REQ-C1 — Identity and headline (M)
The page opens with Grey's name, the VixenTec name, and the headline "Blooded in healthcare IT. Fresh blooms in Rust and AWS."
- AC1: Name, VixenTec and headline are visible without scrolling at 1280×720 and 390×844.
- AC2: The headline is the page's only `<h1>`.

### REQ-C2 — Two equal paths (M)
The hero presents a hiring path (résumé download) and a VixenTec path (start a conversation) with equal visual weight.
- AC1: Both cards sit side by side on desktop and stack on phone.
- AC2: The hiring card links to `/resume.pdf`; the VixenTec card links to the contact section.

### REQ-C3 — Selected work (M)
The page features TrueNorth-MCP, Ruskey, the self-hosted cloud repo and Compass, each with one sentence on what it shows and a link to GitHub.
- AC1: Each card's description matches the repo's current state (for example, Compass is labelled as design stage).
- AC2: No card names or links a hostname of the self-hosted server.

### REQ-C4 — Services (M)
The page lists VixenTec's services for healthcare and other regulated industries: Fractional CIO/CTO, Platform modernization, Moving to AWS, and AI transformation; plus a callout that Grey takes adjacent work (AI transformation, platform architecture, developer tooling).

### REQ-C5 — Experience (M)
The page summarizes VixenTec LLC (2026 – now) and US Monitoring (2015 – 2026, ending as CIO).
- AC1: Every figure on the page also appears on Grey's résumé.

### REQ-C6 — Honest framing (M)
Copy must not overstate experience.
- AC1: AWS is described as recent work, never as long-standing expertise.
- AC2: No unexplained acronyms (IONM, EEG) in page copy. MCP, ADR and HIPAA stay unexpanded: the readers they're aimed at know them.
- AC3: No invented metrics, testimonials or client logos.
- AC4: Experience copy sticks to roles, scope and dates.

### REQ-C7 — Contact (M)
Contact is by email at an address on vixentec.com (Google Workspace / Gmail), plus GitHub. No LinkedIn, no social links, no contact form.

### REQ-C8 — Résumé (M)
A public web edition of the résumé is served at `/resume.html`, and a PDF at `/resume.pdf`.
- AC1: No phone number or street address in the PDF.
- AC2: Document metadata (author, edit history, file paths) is stripped.
- AC3: Content has been reviewed against REQ-C6, and past ventures are named only where approved for publication.

## 2. Privacy

### REQ-P1 — No tracking (M)
- AC1: No analytics, tracking pixels, cookies or local storage.
- AC2: No cookie banner, because none is needed.

### REQ-P2 — No third-party requests (M)
- AC1: Loading the page makes requests only to `vixentec.com`. Fonts are self-hosted (no Google Fonts).
- AC2: Verified with the browser network panel and enforced by CSP (REQ-S2).

### REQ-P3 — Short-lived logging (M)
- AC1: CloudFront standard access logs go to a private, encrypted log bucket in the same account.
- AC2: A lifecycle rule deletes log objects after 7 days.
- AC3: Logs are used only to investigate problems, never for visitor analytics.

## 3. Security

### REQ-S1 — HTTPS only (M)
- AC1: HTTP redirects to HTTPS. TLS 1.2 minimum.
- AC2: HSTS with `max-age` of at least one year and `includeSubDomains`. Preload is a later decision.
- AC3: Every name in the vixentec.com zone that a browser can visit serves HTTPS; HTTP-only subdomains are removed before launch (design §4).

### REQ-S2 — Security headers (M)
Every response carries: a strict Content-Security-Policy (no scripts allowed), `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Frame-Options: DENY` / `frame-ancestors 'none'`, and a restrictive `Permissions-Policy`.
- AC1: securityheaders.com (or an equivalent check) grades A or better.
- AC2: CI fails on any markup in `site/` the CSP would block: a `<script>` or `<style>` element, an event-handler attribute, a `style=` attribute, or a `javascript:` URL.

### REQ-S3 — Private origin (M)
- AC1: The S3 bucket blocks all public access and is readable only by the CloudFront distribution through Origin Access Control.
- AC2: Requesting an object directly from the S3 endpoint returns 403.

### REQ-S4 — DNS hygiene (S)
- AC1: CAA records allow only Amazon to issue certificates for vixentec.com.
- AC2: SPF, DKIM and DMARC are published for the mail domain (`p=quarantine` or stricter once mail is verified).
- C: DNSSEC enabled on the hosted zone.

### REQ-S5 — security.txt (C)
- AC1: `/.well-known/security.txt` lists a contact address and an expiry date.
- AC2: CI fails when the file breaks RFC 9116, or when its expiry is less than 30 days or more than a year away, checked on every pull request and weekly.

## 4. Hosting and operations

### REQ-H1 — Static hosting on AWS (M)
- AC1: S3 + CloudFront + ACM (us-east-1) + Route 53, defined in AWS CDK in `infra/`.
- AC2: No EC2, containers or Lambda origins.

### REQ-H2 — Separate from the self-hosted server (M)
- AC1: Its own CDK app and stack, sharing no resources with the server's stacks.
- AC2: Site content never mentions the server's hostnames.
- AC3: No DNS record in the vixentec.com zone points at Grey's personal cloud, now or after mail leaves Google Workspace. VixenTec and the personal cloud share no hosts, IPs, AWS accounts or credentials.

### REQ-H3 — Canonical host (M)
- AC1: `https://www.vixentec.com/*` redirects (301) to `https://vixentec.com/*`.

### REQ-H4 — CI/CD (M)
- AC1: Every pull request runs checks: secret scanning (`gitleaks`), the privacy denylist, the pre-commit hooks, TypeScript build, CDK tests, `cdk synth`, HTML validation and a check of every local link. A failing check blocks the merge. External links aren't checked on pull requests, because an outside site can fail for reasons no change caused (AC8).
- AC2: A merge to `main` deploys infrastructure and content through GitHub Actions with no manual step.
- AC3: GitHub Actions authenticates to AWS through OIDC; no long-lived AWS keys exist anywhere, including GitHub secrets.
- AC4: The deploy role can be assumed only by this repo's `production` environment, which only `main` may deploy to, and allows only what the CDK deployment needs.
- AC5: A content deploy invalidates the CloudFront cache so a new `resume.pdf` is served within minutes of merging.
- AC6: Third-party actions are pinned to a full commit SHA.
- AC7: The repository is public. No secret, AWS account identifier, personal contact detail beyond the page's own, or self-hosted server hostname is ever committed or printed in a workflow log.
- AC8: A weekly workflow requests every external link without following redirects, and opens an issue (or comments on the open one) when a link fails or redirects, closing it once every link resolves.

### REQ-H5 — Cost (M)
- AC1: Expected steady-state cost is under $5 a month.
- AC2: An AWS Budgets alert emails Grey at $5 a month.

### REQ-H6 — Error page (S)
- AC1: Unknown paths return a styled 404 page with a link home, not an S3 XML error.

### REQ-H7 — Domain at Route 53 (M)
- AC1: vixentec.com is registered with Route 53 Domains and its hosted zone is in Route 53.
- AC2: Google Workspace mail keeps working throughout the move: no lost or bounced mail.
- AC3: Domain privacy protection is on and auto-renew is on.

## 5. Quality

### REQ-Q1 — Accessibility (M)
- AC1: WCAG 2.1 AA: text contrast at least 4.5:1, real links and headings, visible focus states, touch targets at least 44 px.
- AC2: Readable and usable at 390 px wide with no horizontal scrolling.

### REQ-Q2 — Performance (S)
- AC1: Total page weight under 300 KB excluding the résumé PDF.
- AC2: Lighthouse performance and accessibility scores of 95 or higher on mobile.

### REQ-Q3 — Sharing metadata (S)
- AC1: Title, description and Open Graph tags are set so the link previews cleanly in email and chat clients.

## Out of scope

Blog, contact form, newsletter, analytics, comments, multiple pages beyond the 404, CMS, a client-side framework, and any server-side code.

## Decisions

Each decision is a record in [docs/decisions/](decisions/):

- [ADR-0002](decisions/0002-route53-domain.md): vixentec.com moves from Namecheap to Route 53 Domains, with its hosted zone in Route 53
- [ADR-0003](decisions/0003-mail-on-google-workspace.md): Mail stays on Google Workspace at launch, and a later move off Google stays outside the personal cloud
- [ADR-0004](decisions/0004-cdk-typescript.md): The infrastructure is a CDK app written in TypeScript
- [ADR-0005](decisions/0005-ci-cd-with-oidc.md): CI/CD from day one: GitHub Actions with OIDC checks every pull request and deploys every merge to main
- [ADR-0006](decisions/0006-access-logs.md): CloudFront access logs are on, kept for 7 days, and used only to investigate problems
- [ADR-0007](decisions/0007-headline-wording.md): The headline says "Blooded in healthcare IT", not "Old blood"

## Open questions

6. **Where VixenTec mail goes after Google:** a privacy-focused hosted provider, or a small self-hosted mail host in a VixenTec-only AWS account? *(Not needed for launch; design §6.3.)*
