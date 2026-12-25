---
status: partly-built
decisions: [access-logs, cdk-typescript, ci-cd-with-oidc, headline-wording, mail-on-google-workspace, route53-domain, theme-on-the-site]
areas: [content, copy-integrity, delivery, dns, hosting, privacy, quality, resume, security]
---

# Design

How vixentec.com is built. Requirement IDs, such as `CONTENT-1`, refer to the areas in [`requirements/`](requirements/README.md).

## 1. Architecture

```text
Browser
  │  HTTPS (TLS 1.2+, HSTS)
  ▼
Route 53  ── vixentec.com / www.vixentec.com  (A/AAAA alias)
  │
  ▼
CloudFront distribution
  ├─ ACM certificate (us-east-1): vixentec.com, www.vixentec.com
  ├─ CloudFront Function (viewer request): www → apex 301
  ├─ Response headers policy: CSP, HSTS, nosniff, referrer, frame, permissions
  ├─ Custom error response: 403/404 → /404.html (404)
  ├─ Standard access logs → log bucket (private, 7-day expiry)
  └─ Origin: S3 bucket via Origin Access Control
        │
        ▼
S3 bucket (private, block all public access, SSE-S3, versioning on)
  └─ index.html, 404.html, resume.html, css/, fonts/, resume.pdf, robots.txt, .well-known/security.txt
```

No compute. The CloudFront Function is the only code that runs, and it runs at the edge, not in the visitor's browser. (HOSTING-1 to HOSTING-2, SECURITY-7 to SECURITY-8, HOSTING-6)

## 2. Repository layout

```text
vixentec-site/
├── README.md
├── docs/             overview.md, design.md, tasks.md, requirements/, decisions/
├── site/             deployable content (the bucket's contents)
│   ├── index.html
│   ├── 404.html
│   ├── css/site.v3.css   (version in the name; see §5 Caching)
│   ├── fonts/        woff2 subsets + LICENSES/
│   ├── favicon.svg
│   ├── og.png        1200×630, rendered from scripts/og/og.html
│   ├── resume.html
│   ├── resume.pdf
│   ├── robots.txt
│   └── .well-known/security.txt
├── scripts/          hooks, denylist, build-fonts.py, build-og.sh
└── infra/            CDK app (TypeScript)
    ├── bin/site.ts
    ├── lib/site-stack.ts
    ├── functions/www-redirect.js
    └── test/site-stack.test.ts
```

## 3. The page

### 3.1 From canvas to production

The approved design lives on the design canvas. Production is a hand port to plain HTML and CSS: the canvas markup uses an editor runtime that must not ship. The port keeps the canvas's structure and copy, and moves inline styles into the stylesheet (`css/site.v3.css`). The colours, type and hero art have since moved to the estate theme (§3.3), which supersedes the canvas on those points.

### 3.2 Structure

One `index.html`, semantic landmarks, one `<h1>`:

| Section | Element | Content |
|---|---|---|
| Header | `<header>` + `<nav>` | Sakura mark (inline SVG), "Grey · VixenTec", anchors to Work / Services / Experience / Contact |
| Hero | `<section id="top">` | Eyebrow line, h1, subtitle, two path cards; moon-and-branch art (`img/hero.svg`) top right as a CSS background, hidden below 720 px |
| Selected work | `<section id="work">` | Four repo cards (whole card is the link) |
| Services | `<section id="services">` | Four services + "Outside healthcare, too" callout |
| Experience | `<section id="experience">` | Two rows + résumé link |
| Contact | `<footer id="contact">` | Email, GitHub, footer note |

### 3.3 Visual system

Estate, the theme shared across vixygrey's repositories, from `theme/palette.json` in `vixygrey/hallow` ([BRAND.md](../.assets/BRAND.md)):

| Token | Hex | Use |
|---|---|---|
| bg | `#14060b` | Page background |
| panel / panel_soft | `#241018` / `#1d0a12` | Cards |
| current | `#361420` | Borders, rules |
| fg | `#f6ece4` | Body text, headings |
| muted | `#d9c3c8` | Secondary text |
| dim | `#ab8e97` | Tertiary text, dates |
| rose | `#e85d8f` | Accent: links, primary button, second headline line |
| blush | `#f4b6c2` | Link hover, eyebrow line |
| lilac, cyan, mint, peach | `#a99bd8` `#7fc4c0` `#8fb573` `#e3b36a` | Card labels, service rules, tags |
| crimson | `#c2185b` | The short rule under section titles. From the estate artwork, not the terminal palette; never used for text |

The palette also defines `selection`, `comment`, `red` and `yellow`; the page doesn't use them.

All text colours above pass 4.5:1 on `bg` and `panel`; the lowest is `dim` on `panel` at 6.06:1. Don't put `dim` on anything lighter than `panel` (QUALITY-1 to QUALITY-2).

Type: Liberation Serif (headline, section titles, card titles, brand; regular and italic, weight 400 only), Inter (body and path-card titles), JetBrains Mono (labels, tags). Self-hosted as Latin-subset `woff2` with `font-display: swap`, built by `scripts/build-fonts.py`. All three are SIL OFL. (PRIVACY-3 to PRIVACY-4)

Hero art: `img/hero.svg`, a full moon behind a blossoming branch, drawn in the estate colours. It is decorative, so it is a CSS background and carries no text.

### 3.4 Responsive behaviour

Content max width 1120 px. Card rows use flex-wrap with sensible minimum widths so they stack at phone width. Headline uses `clamp(40px, 6vw, 68px)`. No `100vh` traps, no horizontal scroll at 390 px.

### 3.5 Head metadata

`<title>`, meta description, canonical URL, Open Graph title/description/url/image (a static 1200×630 PNG in the palette), `theme-color #14060b`, and an SVG favicon of the sakura mark. (QUALITY-5)

## 4. Security headers

Attached by a CloudFront response headers policy, so they apply to every object including the PDF (SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16):

```text
Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
```

`script-src` is absent, so `default-src 'none'` blocks all scripts. Inline styles are not allowed; everything lives in the stylesheet. `scripts/check-markup.py` fails CI on any markup the policy would block, so a browser never drops it silently.

**HSTS and subdomains.** `includeSubDomains` makes browsers use HTTPS on every `*.vixentec.com` name, so no subdomain may serve plain HTTP only. Google Workspace custom URLs (for example a `mail` CNAME to `ghs.googlehosted.com`) are HTTP-only and would break. The record snapshot (§6.2 step 1) must list every subdomain. Any HTTP-only one is dropped from the zone; they are shortcuts, not mail delivery. MX, SPF, DKIM and DMARC records are unaffected because HSTS applies only to browsers.

## 5. CDK stack

One stack, `VixentecSite`, deployed to `us-east-1` so the ACM certificate and the distribution live in the same region.

| Construct | Key settings |
|---|---|
| `route53.PublicHostedZone` | vixentec.com; `removalPolicy: RETAIN` (a recreated zone gets new nameservers, which would break DNS and mail until the registrar is updated); CAA record `0 issue "amazon.com"`; Google Workspace MX, SPF, DKIM, DMARC and verification records (§6.1) |
| `acm.Certificate` | apex + www, DNS validation |
| `s3.Bucket` | `blockPublicAccess: BLOCK_ALL`, `enforceSSL`, `versioned`, `encryption: S3_MANAGED`, `removalPolicy: RETAIN` |
| `cloudfront.Distribution` | S3 origin with OAC; `enableLogging: true` to the log bucket with prefix `cf/`; `viewerProtocolPolicy: REDIRECT_TO_HTTPS`; `minimumProtocolVersion: TLS_V1_2_2021`; `defaultRootObject: index.html`; `priceClass: PRICE_CLASS_100`; HTTP/2 and HTTP/3 |
| Log bucket | `blockPublicAccess: BLOCK_ALL`, `enforceSSL`, `encryption: S3_MANAGED`, ACLs enabled for CloudFront log delivery (`objectOwnership: OBJECT_WRITER`), lifecycle rule expiring objects after 7 days (PRIVACY-5 to PRIVACY-7) |
| `cloudfront.Function` | viewer-request www → apex 301 |
| `cloudfront.ResponseHeadersPolicy` | §4 |
| Error responses | 403 and 404 → `/404.html` with status 404 |
| `s3deploy.BucketDeployment` | source `../site`, `distribution` + `distributionPaths: ['/*']` for invalidation; `resume.pdf` gets `Content-Type: application/pdf` and `Content-Disposition: inline; filename="Grey-Vixfen-Resume.pdf"` |
| `route53.ARecord` / `AaaaRecord` | apex and www → distribution |
| `budgets.CfnBudget` | $5/month, email alert at 80% and 100% (HOSTING-7 to HOSTING-8). The address comes from the `BUDGET_ALERT_EMAIL` variable on the GitHub `production` environment, never from the repo; PR synth uses `alerts@example.com` |

Caching: HTML and PDF use a short TTL (5 minutes) so updates show quickly even without invalidation; CSS and fonts use a long TTL (one year, `immutable`). Fonts never change in place. The stylesheet carries a hand-bumped version in its name (`site.v1.css`, then `site.v2.css`): any CSS change renames the file and updates the `<link>` in `index.html` and `404.html` in the same pull request. There is no build step, so the rename is manual, and the CI link and markup checks catch a missed reference. The `/*` invalidation refreshes CloudFront's edge caches but not visitors' browsers, which is why the name changes.

Expected cost: Route 53 hosted zone $0.50/month, .com registration about $15/year, plus pennies of S3 and CloudFront within the free tier. (HOSTING-7 to HOSTING-8)

## 6. Domain, email and the server boundary

### 6.1 Email

VixenTec mail stays on Google Workspace (Gmail). The vixentec.com zone holds only Google's mail records, so nothing in it points at the self-hosted server. (HOSTING-5)

Records to carry over from Namecheap exactly as they are today:

| Record | Value |
|---|---|
| MX | Google Workspace MX (`smtp.google.com`, or the older five `aspmx` hosts if that's what's set) |
| TXT (apex) | SPF: `v=spf1 include:_spf.google.com ~all` |
| TXT `google._domainkey` | DKIM public key from the Workspace admin console |
| TXT `_dmarc` | DMARC, starting at `p=none` with reports, then `p=quarantine` (DNS-2 to DNS-5). The report address comes from a `production` environment variable, as the budget's does, never from the repo (DELIVERY-7) |
| TXT (apex) | `google-site-verification=…` and any other verification strings |
| Anything else | Every other record in Namecheap's Advanced DNS (CNAMEs for Workspace, etc.) |

The mail records live in the CDK stack alongside the site records, so the whole zone is in code.

### 6.2 Moving the domain from Namecheap to Route 53

Order matters: move DNS first, then the registration, so mail never stops.

1. **Snapshot** every record in Namecheap's Advanced DNS (export or screenshot). List every subdomain and drop any HTTP-only one (§4, HSTS and subdomains).
2. **Turn off DNSSEC** at Namecheap if it is on, so the DS record is removed from `.com`. Confirm with `dig vixentec.com DS +short` (empty), then wait at least a day for cached DS records to expire. If a DS record still points at Namecheap's keys when the nameservers change, validating resolvers reject the whole domain, mail included.
3. **Create the hosted zone** with CDK and add all records from step 1 plus the site records. Lower TTLs on the Namecheap side to 300 s a day ahead.
4. **Verify** the Route 53 zone answers correctly: `dig @<route53-ns> vixentec.com MX` and the TXT records.
5. **Switch nameservers** at Namecheap to the four Route 53 nameservers. Wait 24–48 h; send test mail.
6. **Prepare the transfer** at Namecheap: confirm DNSSEC is still off, unlock the domain, make sure the registrant email is reachable, get the EPP/auth code. (A domain registered or transferred in the last 60 days can't move yet.)
7. **Start the transfer** in Route 53 Domains, choosing "use the existing hosted zone". Approve the confirmation email. The transfer adds a year of registration (about $15 for .com).
8. **After it completes:** enable privacy protection, auto-renew and transfer lock in Route 53; add DNSSEC later (T5.3).

### 6.3 Later: leaving Google Workspace

Grey plans to move off Google Workspace eventually. VixenTec stays separate from the personal cloud, so VixenTec mail will not run on the personal server. Two paths:

| Option | Fits when | Trade-off |
|---|---|---|
| **A. Privacy-focused hosted provider** (custom-domain mail with IMAP and no ad scanning) | Business mail has to be reliable and Grey doesn't want to be on call for it | Not self-hosted; a small monthly fee |
| **B. Self-hosted mail in a VixenTec-only AWS account** (its own small instance and Elastic IP, outbound relayed through Amazon SES) | Grey wants to own the whole stack and can carry the operations | A second server to patch and watch; deliverability and uptime are on Grey, and missed mail here means missed clients |

Recommendation: **A**. Business mail is where downtime and spam-folder problems cost the most, and it keeps the personal cloud as the place for experiments.

Either way, the cut-over is the same: set up mailboxes and import Gmail; add the new DKIM key alongside Google's; publish SPF covering both; lower the MX TTL; switch MX; watch DMARC reports for a week; then remove Google's records.

The ACM certificate validates by DNS against the Route 53 zone, so the site can be deployed as soon as §6.2 step 5 has propagated, before the registration transfer finishes.

## 7. Deployment (CI/CD)

GitHub Actions, three workflows. (DELIVERY-1 to DELIVERY-15)

```text
pull request ──► check.yml:  gitleaks (full history) → privacy denylist → pre-commit hooks
                             → Markdown (rumdl)
                             → site checks (Prettier, html-validate, stylelint) → local links and assets
                             → markup the CSP allows
                             → security.txt   (check.yml also runs every Monday)
                             → npm ci → tsc → jest → cdk synth   (with infra/)
every Monday ──► external-links.yml: every external link, no redirects followed → open, update or close an issue
merge to main ─► deploy.yml: same checks → assume role via OIDC → cdk deploy --require-approval never
                             └─ BucketDeployment uploads site/ and invalidates CloudFront
```

**AWS side (in the VixenTec account, defined in CDK):**

- `iam.OpenIdConnectProvider` for `token.actions.githubusercontent.com`.
- A `GitHubDeployRole` whose trust policy accepts only the subject `repo:vixygrey/vixentec-site:environment:production` with audience `sts.amazonaws.com`. When a job runs in a GitHub environment, the token's `sub` names the environment, not the branch, so a `ref:refs/heads/main` condition would never match the deploy job. The branch limit comes from the environment's deployment rule, which allows only `main` (below). Together they mean only `main` can get credentials.
- The role may only assume the CDK bootstrap roles (`cdk-hnb659fds-*`) in this account and region. CDK's own roles do the actual deployment, so the GitHub role itself holds almost no permissions.
- The OIDC provider and deploy role live in a small separate stack, `VixentecCiCd`, deployed once by hand from Grey's terminal. Everything after that ships through CI.

**GitHub side:**

- A `production` environment whose deployment branch rule allows only `main` (selected branches, not "all branches"), holding the role ARN as a variable (not a secret, and not a key).
- Branch protection on `main`: pull request required, every `check.yml` job must pass.
- A `PRIVACY_DENYLIST` repository secret holds the self-hosted server's hostnames, domains and IPs, one per line. Until the secret exists (the server's domain hasn't been bought yet) and on pull requests from forks, which get no secrets, the job skips with a warning annotation on every run. Once set, it enforces.
- All third-party actions pinned to commit SHAs; Dependabot keeps them and npm packages current.
- `permissions: id-token: write, contents: read` on the deploy job only.

**Day-to-day:** edit `site/` (or swap `resume.pdf`), open a pull request, merge. That works from GitHub on the iPad or phone too, with no AWS credentials needed on any device.

**Public repository.** The repo is public, which works with this pipeline unchanged. GitHub OIDC, environments and deployment branch rules are all available to public repos at no cost. What follows from it:

- Workflow logs are public. Never echo secrets, environment variables or AWS identifiers; the denylist check prints only file and line, never the matched term.
- Pull requests from forks run `check.yml` with read-only tokens and no secrets. They cannot assume the deploy role: the role trusts only the `production` environment, which only `main` can use. `pull_request_target` is never used.
- Repository setting: require approval before running workflows for all outside contributors.
- `cdk synth` in `check.yml` needs no AWS credentials (no context lookups; `cdk.context.json` is gitignored).

**Local guards.** `scripts/install-hooks.sh` installs the pre-commit framework hooks from `.pre-commit-config.yaml` (revisions pinned to SHAs) and creates the local denylist at `.git/info/privacy-denylist`, outside the tree. Hooks on commit: file hygiene, `gitleaks` with the repo's `.gitleaks.toml` (default rules plus AWS account, hosted zone and distribution IDs, with the placeholders allowed), `editorconfig-checker`, `shellcheck` on the shell scripts, `actionlint` on the workflows, `scripts/check-action-pins.py` on the workflows' `uses:` pins, the denylist, and a Conventional Commits check on the message.

**Rollback:** revert the commit and merge; the bucket is versioned as a backstop.

## 8. Verification

| Check | Tool | Requirement |
|---|---|---|
| CDK assertions: bucket private, OAC set, TLS policy, headers policy attached, log bucket expiry 7 days, deploy role trust limited to the `production` environment subject | `infra/test` (Jest), run in CI | SECURITY-1, SECURITY-4, SECURITY-7, SECURITY-14 to SECURITY-16, PRIVACY-5 to PRIVACY-6, DELIVERY-4, DELIVERY-13 |
| Only same-origin requests | Browser network panel | PRIVACY-3 to PRIVACY-4 |
| Headers grade | securityheaders.com | SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16 |
| Direct S3 request is 403 | `curl` the bucket endpoint | SECURITY-7 to SECURITY-8 |
| www redirect | `curl -I https://www.vixentec.com/` | HOSTING-6 |
| Accessibility and performance | Lighthouse mobile, axe | QUALITY-1 to QUALITY-4 |
| PDF metadata clean | `exiftool resume.pdf` | RESUME-1 to RESUME-4 |
| No markup the CSP blocks, and one stylesheet version on every page | `scripts/check-markup.py` (hook and CI) | SECURITY-4 to SECURITY-6 |
| Every external link answers 2xx without a redirect | `scripts/check-links.py --external` (weekly, `external-links.yml`) | DELIVERY-8, DELIVERY-14 to DELIVERY-15 |
| Every local link, asset and `#fragment` in `site/` resolves | `scripts/check-links.py` (hook and CI) | DELIVERY-1 |
| `security.txt` follows RFC 9116 and expires between 30 days and a year from now | `scripts/check-security-txt.py` (hook, CI and weekly) | SECURITY-12 to SECURITY-13 |
| Every `uses:` in the workflows pinned to a commit SHA, or a `docker://` image to its digest | `scripts/check-action-pins.py` (hook, so the `pre-commit hooks` job) | DELIVERY-6 |
| No secrets, AWS identifiers or server hostnames in the repo | `gitleaks`, privacy denylist (hooks and CI) | HOSTING-3 to HOSTING-5, DELIVERY-1, DELIVERY-7 |
