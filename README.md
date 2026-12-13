<img src=".assets/vixentec-masthead.png" alt="VixenTec, the study: a full moon behind a blossoming branch, on a night sky with drifting petals" width="100%">

# 🌸 vixentec-site

**Old blood in healthcare IT. Fresh blooms in Rust and AWS.**

The source and infrastructure for [vixentec.com](https://vixentec.com): a single static page for Grey and VixenTec LLC.

The page does two jobs:

- It is the professional link for full-time applications (director, principal and architect roles).
- It is the front door for VixenTec's fractional CIO/CTO work in healthcare and other regulated industries, plus AI transformation and other work in Grey's wheelhouse.

## What's here

| Path | What it is |
|---|---|
| `specs/OVERVIEW.md` | Why the site exists, who it's for, and what it deliberately isn't |
| `specs/requirements.md` | What the site and its hosting must do, with acceptance criteria |
| `specs/design.md` | How it's built: page structure, AWS architecture, security headers, deploy flow |
| `specs/tasks.md` | The build plan, in order, traced to requirements |
| `site/` | The page: `index.html`, a versioned stylesheet, self-hosted fonts, `resume.pdf` *(planned)* |
| `infra/` | AWS CDK app for S3, CloudFront, ACM and Route 53 *(planned)* |

## Principles

- **Static and small.** Plain HTML and CSS. No client-side JavaScript, no framework, no build step for the page.
- **Private by default.** No analytics, no cookies, no third-party requests, including fonts.
- **Cheap and boring to run.** S3 + CloudFront. No servers to patch. Target cost: about $1–2 a month.
- **Separate from the self-hosted server.** Its own stack, its own domain. The page never names the server's hostnames.
- **Honest copy.** Nothing on the page claims more than Grey has done. AWS experience is presented as recent.

## Deploying

Merges to `main` deploy automatically through GitHub Actions, which signs in to AWS with OIDC (no stored keys). Pull requests run the checks first. To change the page or swap the résumé: edit `site/`, open a pull request, merge.

Local checks *(once `infra/` exists)*:

```sh
cd infra
npm ci
npm test
npx cdk diff
```

## Status

Phase 1 (repo and content) is done, apart from T1.12, which waits on a domain purchase: the page is built in `site/` and the repo guards and privacy checks run on every pull request. Nothing is deployed yet. Next come the web résumé (Phase 2) and the AWS infrastructure (Phase 3). See `specs/tasks.md`.

## License

Content © VixenTec LLC. Fonts are under the SIL Open Font License; see `site/fonts/LICENSES`.

---

🌸 VixenTec is part of [the estate](https://github.com/vixygrey), vixygrey's family of projects.
