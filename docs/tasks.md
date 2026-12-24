# Tasks

In build order. Each task names the requirements it satisfies. Check a box when its acceptance criteria pass, not when the code is written.

## Phase 0 — Decisions

- [x] **T0.1** Registrar: transfer vixentec.com from Namecheap to Route 53. *(HOSTING-10 to HOSTING-12)*
- [x] **T0.2** Mail: stay on Google Workspace; nothing points at the self-hosted server. *(HOSTING-3 to HOSTING-5, HOSTING-13, SECURITY-9 to SECURITY-11)*
- [x] **T0.3** CDK language: TypeScript.
- [x] **T0.4** Deploy path: CI/CD from day one with GitHub Actions + OIDC. *(DELIVERY-1 to DELIVERY-15)*
- [x] **T0.5** Access logs: on, 7-day retention. *(PRIVACY-5 to PRIVACY-7)*
- [ ] **T0.6** Set up a VixenTec-only AWS account (AWS Organizations) with IAM Identity Center login for Grey. *(HOSTING-13, DELIVERY-11)*

## Phase 1 — Repo and content

- [x] **T1.1** Create the `vixentec-site` repo with this README, OVERVIEW and specs. Description starts with 🌸.
- [x] **T1.2** Port the canvas design to `site/index.html` + `site/css/site.v1.css`: semantic HTML, no inline styles, no scripts. *(CONTENT-1 to CONTENT-19, SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16)*
- [x] **T1.3** Self-host fonts: Latin `woff2` subsets of Space Grotesk, Inter and JetBrains Mono, with OFL licences in `site/fonts/LICENSES`. *(PRIVACY-3 to PRIVACY-4)*
- [x] **T1.4** Draw the sakura mark as an SVG favicon; make a 1200×630 Open Graph image. *(QUALITY-5)*
- [x] **T1.5** Add head metadata: title, description, canonical, Open Graph, theme colour. *(QUALITY-5)*
- [x] **T1.6** Write `404.html` in the same style with a link home. *(HOSTING-9)*
- [x] **T1.7** Add `robots.txt` and `.well-known/security.txt`. *(SECURITY-12 to SECURITY-13)*
- [x] **T1.8** Copy review against CONTENT-11 to CONTENT-14: no overstated AWS, no unexplained acronyms, no invented figures, Experience limited to roles, scope and dates. *(CONTENT-11 to CONTENT-14, CONTENT-18)*
- [x] **T1.9** Check contrast for every text/background pair, including `dim` on `panel`; check focus states and 44 px targets; check at 390 px. (`dim` on `panel` is 4.55:1; nothing lighter.) *(QUALITY-1 to QUALITY-2)*
- [x] **T1.10** Repo guards: `.gitignore`, `.editorconfig`, `AGENTS.md`, pre-commit hooks, gitleaks config, privacy denylist, and the privacy jobs in `check.yml`. *(HOSTING-3 to HOSTING-5, DELIVERY-1, DELIVERY-7)*
- [x] **T1.11** On GitHub: make the repo public, require approval for outside contributors' workflow runs, and protect `main` with the `check.yml` jobs. *(DELIVERY-1, DELIVERY-7, DELIVERY-9)*
- [ ] **T1.12** Once the private server's domain is bought: add it (bare, with TLD) to `.git/info/privacy-denylist` and to the `PRIVACY_DENYLIST` repository secret; confirm the CI warning is gone. Until then the denylist job skips with a warning. *(HOSTING-3 to HOSTING-5, DELIVERY-7)*
- [x] **T1.13** Move the page to the estate theme: Estate colours, Liberation Serif headings, the moon-and-branch hero art, favicon, `theme-color` and Open Graph image, plus the repository masthead, social preview and `.assets/BRAND.md`. Done when `liberation-serif-400.woff2` and `liberation-serif-400-italic.woff2` (from `scripts/build-fonts.py`) and the Liberation OFL licence are in `site/fonts/`, and `dim` on `panel` is checked again. *(PRIVACY-3 to PRIVACY-4, QUALITY-1 to QUALITY-2, QUALITY-5)*

## Phase 2 — Résumé (separate conversation)

- [x] **T2.1** Write the web edition of the résumé from the newest version. *(RESUME-1 to RESUME-5)*
- [ ] **T2.2** Remove phone and street address; align summary and VixenTec line with the site. *(RESUME-1 to RESUME-5, CONTENT-11 to CONTENT-14, CONTENT-18)*
- [ ] **T2.3** Review how past ventures are named and confirm each is approved for publication. *(RESUME-5)*
- [ ] **T2.4** Export to PDF with personal information removed; verify with `exiftool`. *(RESUME-3)*
- [x] **T2.5** Save as `site/resume.pdf`.

## Phase 3 — Infrastructure

- [ ] **T3.1** Scaffold `infra/` CDK app; stack `VixentecSite` in us-east-1; `cdk bootstrap` the VixenTec account. *(HOSTING-1 to HOSTING-2, HOSTING-3 to HOSTING-5)*
- [ ] **T3.2** `VixentecCiCd` stack: GitHub OIDC provider and deploy role trusting only `repo:vixygrey/vixentec-site:environment:production`; deploy it once by hand. *(DELIVERY-3, DELIVERY-4, DELIVERY-11, DELIVERY-13)*
- [ ] **T3.3** Extend `check.yml` with the infra and site jobs: build, tests, synth, HTML validation and link check on every pull request; add them to the required checks protecting `main`. *(DELIVERY-1, DELIVERY-9, DELIVERY-10)*
- [ ] **T3.4** `deploy.yml`: on merge to `main`, run checks, assume the role via OIDC, `cdk deploy`; `production` environment restricted to `main`; actions pinned to SHAs; Dependabot on. *(DELIVERY-2, DELIVERY-4, DELIVERY-5, DELIVERY-6, DELIVERY-12)*
- [ ] **T3.5** Snapshot every DNS record in Namecheap's Advanced DNS; list every subdomain and drop any HTTP-only one (design §4); lower TTLs to 300 s. *(HOSTING-10 to HOSTING-12, SECURITY-3)*
- [ ] **T3.6** Turn off DNSSEC at Namecheap if on; confirm `dig vixentec.com DS +short` is empty and wait a day before any nameserver change (design §6.2). *(HOSTING-11)*
- [ ] **T3.7** Hosted zone (`RETAIN`) with CAA record and all existing Google Workspace records (design §6.1). *(SECURITY-9 to SECURITY-11, HOSTING-10 to HOSTING-12)*
- [ ] **T3.8** Verify the Route 53 zone with `dig` against its nameservers, then switch Namecheap's nameservers to Route 53; confirm mail still arrives. *(HOSTING-11)*
- [ ] **T3.9** ACM certificate for apex + www with DNS validation. *(SECURITY-1 to SECURITY-3)*
- [ ] **T3.10** Private, versioned, encrypted S3 bucket with SSL enforced. *(SECURITY-7 to SECURITY-8)*
- [ ] **T3.11** Log bucket with 7-day expiry. *(PRIVACY-5 to PRIVACY-7)*
- [ ] **T3.12** CloudFront distribution with OAC, HTTPS redirect, TLS 1.2 policy, default root object, error responses, logging to the log bucket. *(SECURITY-1 to SECURITY-3, SECURITY-7 to SECURITY-8, SECURITY-14, HOSTING-9, PRIVACY-5 to PRIVACY-7)*
- [ ] **T3.13** Response headers policy from design §4. *(SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16)*
- [ ] **T3.14** CloudFront Function for www → apex. *(HOSTING-6)*
- [ ] **T3.15** BucketDeployment with invalidation and PDF headers; cache TTLs per design §5. *(DELIVERY-5)*
- [ ] **T3.16** Route 53 A/AAAA alias records for apex and www.
- [ ] **T3.17** $5 monthly budget with email alerts. *(HOSTING-7 to HOSTING-8)*
- [ ] **T3.18** CDK assertion tests for bucket privacy, OAC, TLS, headers policy, log expiry, zone retention and deploy-role trust. *(SECURITY-1 to SECURITY-8, SECURITY-14 to SECURITY-16, PRIVACY-5 to PRIVACY-7, DELIVERY-4, DELIVERY-5, DELIVERY-13)*
- [ ] **T3.19** Tighten DMARC from `p=none` to `p=quarantine` once reports are clean. *(SECURITY-17)*
- [ ] **T3.20** Transfer the registration: confirm DNSSEC is still off, unlock, get the auth code, start the transfer in Route 53 Domains using the existing hosted zone, approve the email. *(HOSTING-10 to HOSTING-12)*
- [ ] **T3.21** After transfer: privacy protection, auto-renew and transfer lock on. *(HOSTING-12)*

## Phase 4 — Launch checks

- [ ] **T4.1** First merge to `main` deploys through CI; site loads at <https://vixentec.com>. *(DELIVERY-1 to DELIVERY-15)*
- [ ] **T4.2** www redirect returns 301 to apex. *(HOSTING-6)*
- [ ] **T4.3** Direct S3 object URL returns 403. *(SECURITY-7 to SECURITY-8)*
- [ ] **T4.4** Network panel shows only vixentec.com requests; no cookies set. *(PRIVACY-1 to PRIVACY-2, PRIVACY-3 to PRIVACY-4)*
- [ ] **T4.5** securityheaders.com grade A or better. *(SECURITY-4 to SECURITY-6, SECURITY-15 to SECURITY-16)*
- [ ] **T4.6** Lighthouse mobile ≥ 95 for performance and accessibility; page weight < 300 KB. *(QUALITY-1 to QUALITY-2, QUALITY-3 to QUALITY-4)*
- [ ] **T4.7** Send a test email to the contact address the page shows (Gmail); DMARC report clean. *(CONTENT-15, SECURITY-9 to SECURITY-11, SECURITY-17)*
- [ ] **T4.8** Swap a test `resume.pdf` through a pull request from the phone or iPad; confirm the new file is served within minutes of merging. *(DELIVERY-2, DELIVERY-5)*
- [ ] **T4.9** Confirm log objects appear and the oldest are gone after 7 days. *(PRIVACY-5 to PRIVACY-7)*
- [ ] **T4.10** Link preview looks right in an email client. *(QUALITY-5)*
- [ ] **T4.11** `curl -I https://vixentec.com/.well-known/security.txt` returns 200 with `Content-Type: text/plain`, confirming the dot-prefixed folder was uploaded. *(SECURITY-12 to SECURITY-13)*

## Phase 5 — After launch

- [ ] **T5.1** Put vixentec.com on the résumé header, application "website" fields and email signature.
- [ ] **T5.2** Revisit log retention after a few months: keep 7 days or turn off. *(PRIVACY-5 to PRIVACY-7)*
- [ ] **T5.3** Consider DNSSEC and HSTS preload once the setup is stable. *(SECURITY-1 to SECURITY-3, SECURITY-9 to SECURITY-11)*
- [ ] **T5.4** Review the Selected work cards whenever a featured repo changes direction.
- [ ] **T5.5** Choose where VixenTec mail goes after Google (design §6.3, open question 6), then cut over in stages. Nothing touches the self-hosted server. *(HOSTING-5, HOSTING-13, SECURITY-9 to SECURITY-11, SECURITY-17)*
- [ ] **T5.6** Renew `/.well-known/security.txt` before its `Expires` date (2027-11-30), keeping it under a year ahead. The `security.txt` check starts failing 30 days before. *(SECURITY-12 to SECURITY-13)*
