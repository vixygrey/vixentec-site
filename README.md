<!-- markdownlint-disable MD033 MD041 -->
<!-- MD033 and MD041 are off: the README opens with the masthead image, which needs HTML for its width, before the title. -->
<img src=".assets/vixentec-masthead.png" alt="VixenTec, the parlour: a masthead Gildframe drew, with a full moon behind a blossoming branch that grows from a trunk on dark ground, in a deep sage-green night sky, petals drifting, and the tagline: Blooded in healthcare IT. Fresh blooms in Rust and AWS." width="100%">

# 🦊 vixentec-site

**Blooded in healthcare IT. Fresh blooms in Rust and AWS.**

The source and infrastructure for [vixentec.com](https://vixentec.com): a single static page for Grey and VixenTec LLC.

The page does two jobs:

- It is the professional link for full-time applications (director, principal and architect roles).
- It is the front door for VixenTec's fractional CIO/CTO work in healthcare and other regulated industries, plus AI transformation and other work in Grey's wheelhouse.

> **Status: early development.** The page is built in `site/`, and the repo guards and privacy checks run on every pull request; the privacy denylist waits on a domain purchase (#8). The web résumé is in place as `site/resume.html` and `site/resume.pdf`, and the [Résumé](https://github.com/vixygrey/vixentec-site/milestone/1) milestone takes off what must not be public. Nothing is deployed yet: the AWS infrastructure in `infra/` comes with the [Infrastructure](https://github.com/vixygrey/vixentec-site/milestone/2) milestone, then the [Launch](https://github.com/vixygrey/vixentec-site/milestone/3) checks, and [After launch](https://github.com/vixygrey/vixentec-site/milestone/4) holds the hardening that follows.

## What's here

| Path | What it is |
|---|---|
| `site/` | The page: `index.html`, a versioned stylesheet, self-hosted fonts, `resume.pdf` *(planned)* |
| `infra/` | AWS CDK app for S3, CloudFront, ACM and Route 53 *(planned)* |

## Documents

- [AGENTS.md](AGENTS.md): how work is done in this repository, for agents and people, including the public-repository privacy rules.
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute, in short.
- [SECURITY.md](SECURITY.md): how to report a vulnerability privately, and what to expect.
- [docs/decisions/](docs/decisions/): the design decisions, each with its context and costs.
- [docs/overview.md](docs/overview.md): why the site exists, who it's for, and what it deliberately isn't.
- [docs/specs/](docs/specs/README.md): what the site and its hosting must do, one spec per file, each requirement with the check that proves it.
- [docs/design.md](docs/design.md): how it's built: page structure, AWS architecture, security headers, and deploy flow.
- [.assets/BRAND.md](.assets/BRAND.md): VixenTec's room, palette tokens, and voice on the estate.

## Principles

- **Static and small.** Plain HTML and CSS. No client-side JavaScript, no framework, no build step for the page.
- **Private by default.** No analytics, no cookies, no third-party requests, including fonts.
- **Cheap and boring to run.** S3 + CloudFront. No servers to patch. Target cost: about $1–2 a month.
- **Separate from the self-hosted server.** Its own stack, its own domain. The page never names the server's hostnames.
- **Honest copy.** Nothing on the page claims more than Grey has done. AWS experience is presented as recent.

## Deploying

*Planned: this arrives with the AWS infrastructure in `infra/` (the [Infrastructure](https://github.com/vixygrey/vixentec-site/milestone/2) milestone). Nothing is deployed yet.*

Merges to `main` will deploy automatically through GitHub Actions, which signs in to AWS with OIDC (no stored keys). Pull requests run the checks first. To change the page or swap the résumé: edit `site/`, open a pull request, merge.

Local checks *(once `infra/` exists)*:

```sh
cd infra
npm ci
npm test
npx cdk diff
```

## License

The code, configuration, scripts, workflows and documents are under the [MIT License](LICENSE), © VixenTec LLC.
The page copy, the résumé and the artwork, in `site/` and `.assets/`, are © VixenTec LLC, all rights reserved: the MIT License does not cover them.
Fonts are under the SIL Open Font License; see `site/fonts/LICENSES`.

---

🦊 VixenTec is part of [the estate](https://github.com/vixygrey), vixygrey's family of projects.
