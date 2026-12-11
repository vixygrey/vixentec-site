# Design

How vixentec.com is built. Requirement IDs refer to `requirements.md`.

## 1. Architecture

```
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
  └─ index.html, 404.html, css/, fonts/, resume.pdf, robots.txt, .well-known/security.txt
```

No compute. The CloudFront Function is the only code that runs, and it runs at the edge, not in the visitor's browser. (REQ-H1, REQ-S3, REQ-H3)

## 2. Repository layout

```
vixentec-site/
├── README.md
├── OVERVIEW.md
├── specs/            requirements.md, design.md, tasks.md
├── site/             deployable content (the bucket's contents)
│   ├── index.html
│   ├── 404.html
│   ├── css/site.css
│   ├── fonts/        woff2 subsets + LICENSES
│   ├── resume.pdf
│   ├── robots.txt
│   └── .well-known/security.txt
└── infra/            CDK app (TypeScript)
    ├── bin/site.ts
    ├── lib/site-stack.ts
    ├── functions/www-redirect.js
    └── test/site-stack.test.ts
```

## 3. The page

### 3.1 From canvas to production
The approved design lives on the design canvas. Production is a hand port to plain HTML and CSS: the canvas markup uses an editor runtime that must not ship. The port keeps the canvas's structure, copy and colours, and moves inline styles into `css/site.css`.

### 3.2 Structure
One `index.html`, semantic landmarks, one `<h1>`:

| Section | Element | Content |
|---|---|---|
| Header | `<header>` + `<nav>` | Sakura mark (inline SVG), "Grey · VixenTec", anchors to Work / Services / Experience / Contact |
| Hero | `<section id="top">` | Eyebrow line, h1, subtitle, two path cards |
| Selected work | `<section id="work">` | Four repo cards (whole card is the link) |
| Services | `<section id="services">` | Four services + "Outside healthcare, too" callout |
| Experience | `<section id="experience">` | Two rows + résumé link |
| Contact | `<footer id="contact">` | Email, GitHub, footer note |

### 3.3 Visual system
Dracula-Sakura, from `vixygrey-linux-setup/theme/palette.json`:

| Token | Hex | Use |
|---|---|---|
| bg | `#282a36` | Page background |
| panel / panel_soft | `#323448` / `#2f3144` | Cards |
| current | `#4b4963` | Borders, rules |
| fg | `#f8f8f2` | Body text, headings |
| muted | `#ddd2f7` | Secondary text |
| dim | `#a297cb` | Tertiary text, dates |
| rose | `#ff9fe3` | Accent: links, primary button, second headline line |
| blush | `#ffc2ec` | Link hover |
| lilac, cyan, mint, peach | `#d4b2ff` `#9be7ff` `#8af7cf` `#ffcf93` | Card labels, service rules, tags |

All text colours above pass 4.5:1 on `bg` and `panel`; verify `dim` on `panel` during build (REQ-Q1).

Type: Space Grotesk (headings), Inter (body), JetBrains Mono (labels, tags). Self-hosted as Latin-subset `woff2` with `font-display: swap`. All three are SIL OFL. (REQ-P2)

### 3.4 Responsive behaviour
Content max width 1120 px. Card rows use flex-wrap with sensible minimum widths so they stack at phone width. Headline uses `clamp(40px, 6vw, 68px)`. No `100vh` traps, no horizontal scroll at 390 px.

### 3.5 Head metadata
`<title>`, meta description, canonical URL, Open Graph title/description/url/image (a static 1200×630 PNG in the palette), `theme-color #282a36`, and an SVG favicon of the sakura mark. (REQ-Q3)

## 4. Security headers

Attached by a CloudFront response headers policy, so they apply to every object including the PDF (REQ-S2):

```
Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
```

`script-src` is absent, so `default-src 'none'` blocks all scripts. Inline styles are not allowed; everything lives in `site.css`.

## 5. CDK stack

One stack, `VixentecSite`, deployed to `us-east-1` so the ACM certificate and the distribution live in the same region.

| Construct | Key settings |
|---|---|
| `route53.PublicHostedZone` | vixentec.com; CAA record `0 issue "amazon.com"`; Google Workspace MX, SPF, DKIM, DMARC and verification records (§6.1) |
| `acm.Certificate` | apex + www, DNS validation |
| `s3.Bucket` | `blockPublicAccess: BLOCK_ALL`, `enforceSSL`, `versioned`, `encryption: S3_MANAGED`, `removalPolicy: RETAIN` |
| `cloudfront.Distribution` | S3 origin with OAC; `enableLogging: true` to the log bucket with prefix `cf/`; `viewerProtocolPolicy: REDIRECT_TO_HTTPS`; `minimumProtocolVersion: TLS_V1_2_2021`; `defaultRootObject: index.html`; `priceClass: PRICE_CLASS_100`; HTTP/2 and HTTP/3 |
| Log bucket | `blockPublicAccess: BLOCK_ALL`, `enforceSSL`, `encryption: S3_MANAGED`, ACLs enabled for CloudFront log delivery (`objectOwnership: OBJECT_WRITER`), lifecycle rule expiring objects after 7 days (REQ-P3) |
| `cloudfront.Function` | viewer-request www → apex 301 |
| `cloudfront.ResponseHeadersPolicy` | §4 |
| Error responses | 403 and 404 → `/404.html` with status 404 |
| `s3deploy.BucketDeployment` | source `../site`, `distribution` + `distributionPaths: ['/*']` for invalidation; `resume.pdf` gets `Content-Type: application/pdf` and `Content-Disposition: inline; filename="Grey-Vixfen-Resume.pdf"` |
| `route53.ARecord` / `AaaaRecord` | apex and www → distribution |
| `budgets.CfnBudget` | $5/month, email alert at 80% and 100% (REQ-H5) |

Caching: HTML and PDF use a short TTL (5 minutes) so updates show quickly even without invalidation; CSS and fonts use a long TTL (one year) with versioned file names (`site.v2.css`).

Expected cost: Route 53 hosted zone $0.50/month, .com registration about $15/year, plus pennies of S3 and CloudFront within the free tier. (REQ-H5)

## 6. Domain, email and the server boundary

### 6.1 Email
VixenTec mail stays on Google Workspace (Gmail). The vixentec.com zone holds only Google's mail records, so nothing in it points at the self-hosted server. (REQ-H2 AC3)

Records to carry over from Namecheap exactly as they are today:

| Record | Value |
|---|---|
| MX | Google Workspace MX (`smtp.google.com`, or the older five `aspmx` hosts if that's what's set) |
| TXT (apex) | SPF: `v=spf1 include:_spf.google.com ~all` |
| TXT `google._domainkey` | DKIM public key from the Workspace admin console |
| TXT `_dmarc` | DMARC, starting at `p=none` with reports, then `p=quarantine` (REQ-S4) |
| TXT (apex) | `google-site-verification=…` and any other verification strings |
| Anything else | Every other record in Namecheap's Advanced DNS (CNAMEs for Workspace, etc.) |

The mail records live in the CDK stack alongside the site records, so the whole zone is in code.

### 6.2 Moving the domain from Namecheap to Route 53
Order matters: move DNS first, then the registration, so mail never stops.

1. **Snapshot** every record in Namecheap's Advanced DNS (export or screenshot).
2. **Create the hosted zone** with CDK and add all records from step 1 plus the site records. Lower TTLs on the Namecheap side to 300 s a day ahead.
3. **Verify** the Route 53 zone answers correctly: `dig @<route53-ns> vixentec.com MX` and the TXT records.
4. **Switch nameservers** at Namecheap to the four Route 53 nameservers. Wait 24–48 h; send test mail.
5. **Prepare the transfer** at Namecheap: turn off DNSSEC if on, unlock the domain, make sure the registrant email is reachable, get the EPP/auth code. (A domain registered or transferred in the last 60 days can't move yet.)
6. **Start the transfer** in Route 53 Domains, choosing "use the existing hosted zone". Approve the confirmation email. The transfer adds a year of registration (about $15 for .com).
7. **After it completes:** enable privacy protection, auto-renew and transfer lock in Route 53; add DNSSEC later (T5.3).

### 6.3 Later: leaving Google Workspace
Grey plans to move off Google Workspace eventually. VixenTec stays separate from the personal cloud, so VixenTec mail will not run on the personal server. Two paths:

| Option | Fits when | Trade-off |
|---|---|---|
| **A. Privacy-focused hosted provider** (custom-domain mail with IMAP and no ad scanning) | Business mail has to be reliable and Grey doesn't want to be on call for it | Not self-hosted; a small monthly fee |
| **B. Self-hosted mail in a VixenTec-only AWS account** (its own small instance and Elastic IP, outbound relayed through Amazon SES) | Grey wants to own the whole stack and can carry the operations | A second server to patch and watch; deliverability and uptime are on Grey, and missed mail here means missed clients |

Recommendation: **A**. Business mail is where downtime and spam-folder problems cost the most, and it keeps the personal cloud as the place for experiments.

Either way, the cut-over is the same: set up mailboxes and import Gmail; add the new DKIM key alongside Google's; publish SPF covering both; lower the MX TTL; switch MX; watch DMARC reports for a week; then remove Google's records.

The ACM certificate validates by DNS against the Route 53 zone, so the site can be deployed as soon as step 4 has propagated, before the registration transfer finishes.

## 7. Deployment (CI/CD)

GitHub Actions, two workflows. (REQ-H4)

```
pull request ──► check.yml:  npm ci → tsc → jest → cdk synth → HTML validate → link check
merge to main ─► deploy.yml: same checks → assume role via OIDC → cdk deploy --require-approval never
                             └─ BucketDeployment uploads site/ and invalidates CloudFront
```

**AWS side (in the VixenTec account, defined in CDK):**
- `iam.OpenIdConnectProvider` for `token.actions.githubusercontent.com`.
- A `GitHubDeployRole` whose trust policy accepts only `repo:vixygrey/vixentec-site:ref:refs/heads/main` with audience `sts.amazonaws.com`.
- The role may only assume the CDK bootstrap roles (`cdk-hnb659fds-*`) in this account and region. CDK's own roles do the actual deployment, so the GitHub role itself holds almost no permissions.
- The OIDC provider and deploy role live in a small separate stack, `VixentecCiCd`, deployed once by hand from Grey's terminal. Everything after that ships through CI.

**GitHub side:**
- A `production` environment that only `main` can deploy to, holding the role ARN as a variable (not a secret, and not a key).
- Branch protection on `main`: pull request required, `check.yml` must pass.
- All third-party actions pinned to commit SHAs; Dependabot keeps them and npm packages current.
- `permissions: id-token: write, contents: read` on the deploy job only.

**Day-to-day:** edit `site/` (or swap `resume.pdf`), open a pull request, merge. That works from GitHub on the iPad or phone too, with no AWS credentials needed on any device.

**Rollback:** revert the commit and merge; the bucket is versioned as a backstop.

## 8. Verification

| Check | Tool | Requirement |
|---|---|---|
| CDK assertions: bucket private, OAC set, TLS policy, headers policy attached, log bucket expiry 7 days, deploy role trust limited to `main` | `infra/test` (Jest), run in CI | REQ-S1, S2, S3, P3, H4 |
| Only same-origin requests | Browser network panel | REQ-P2 |
| Headers grade | securityheaders.com | REQ-S2 |
| Direct S3 request is 403 | `curl` the bucket endpoint | REQ-S3 |
| www redirect | `curl -I https://www.vixentec.com/` | REQ-H3 |
| Accessibility and performance | Lighthouse mobile, axe | REQ-Q1, Q2 |
| PDF metadata clean | `exiftool resume.pdf` | REQ-C8 |
