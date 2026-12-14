# Repository Instructions (`vixentec-site`)

## 1. Core Mandate: Security, Privacy, and Engineering Integrity

- **Privacy and security are the #1 priority at all times.** Every CDK construct, IAM policy, response header, DNS record, workflow and line of page markup defaults to least privilege, defense in depth and zero third-party exposure.
- **Do it right the first time, regardless of effort.** Implement complete, root-cause, production-grade solutions.
- **No hacks or workarounds.** Do not loosen the CSP, add `'unsafe-inline'`, widen the deploy role's trust or permissions, make the bucket public, skip or disable a CI check, or leave "fix later" shortcuts. If something needs extra engineering to work under the security constraints (for example a style that seems to need an inline attribute, or a deploy step that seems to need broader IAM), build the proper solution.
- **The page stays static.** Plain HTML and CSS: no client-side JavaScript, no framework, no build step for `site/`, no third-party requests (fonts are self-hosted), no analytics, cookies or local storage (REQ-P1, REQ-P2, REQ-S2).

## 2. Public Repository Hygiene and the Server Boundary

This repository is **public**. Nothing committed to Git, written in a commit message or put in a pull request may compromise VixenTec's AWS account, Grey's privacy, or the separate self-hosted cloud:

- **Zero secrets or keys.** Never commit AWS access keys, tokens, DKIM private material, auth/EPP codes or any credential. GitHub Actions authenticates through OIDC; no long-lived AWS keys exist anywhere, GitHub secrets included (REQ-H4 AC3).
- **Zero account-identifying data.** Never commit real AWS account IDs, Route 53 hosted zone IDs, role ARNs, distribution IDs or bucket names. Account-specific values come from the deploy environment (the role ARN is a GitHub `production` environment variable) or are resolved at synth/deploy time. Examples, docs and tests use placeholders such as `123456789012`, `Z00000000000000000000` and `E0000000000000`.
- **The server boundary is absolute (REQ-H2).** Never name, link or reference the self-hosted server's hostnames, IPs or domains anywhere in this repo: page copy, DNS records, docs, tests, commits or PRs. No record in the vixentec.com zone may point at the personal cloud. The two share no hosts, accounts or credentials.
- **Personal data.** The only contact details that may appear are the public ones on the page: the vixentec.com address in its contact section, and `github.com/vixygrey`. The page writes that address as HTML character references, so it is never written in plain text anywhere else in the repository, other than inside `resume.pdf` and in `site/.well-known/security.txt`, which must give a real address. Never commit a phone number, street address or personal email address, including inside `resume.pdf` or its metadata (REQ-C8).
- **The server denylist.** The server's hostnames live only in the local `.git/info/privacy-denylist` and the `PRIVACY_DENYLIST` repository secret. Never write them into a tracked file, a test fixture, a commit message or a log, not even to test the check.
- **Public logs.** Workflow logs are public. Never echo secrets, environment variables or AWS identifiers in a workflow. Never use `pull_request_target`. The budget alert address comes from the `BUDGET_ALERT_EMAIL` environment variable, never the repo.
- **Gitignore enforcement.** `cdk.out/`, `cdk.context.json`, `node_modules/`, `.env*`, local AWS profiles and OS cruft (`.DS_Store`) stay gitignored. Check `git status` before staging.
- **Pre-commit and CI guards.** Run `scripts/install-hooks.sh` once per clone before committing. It installs the hooks (`.pre-commit-config.yaml`: file hygiene, `gitleaks` with `.gitleaks.toml`, `editorconfig-checker`, the privacy denylist, and a Conventional Commits check) and creates the local denylist. They run before each git commit and again on every commit being pushed, where each commit's files and message are checked as that commit has them. jj never runs git hooks, so jj users push with `jj push` (section 3), never plain `jj git push`. Never bypass hooks with `--no-verify`. Every PR must pass the `check.yml` jobs: full-history `gitleaks`, the denylist, the pre-commit hooks, and the infra checks (section 6).

## 3. Version Control: Trunk-Based Development and Pull Requests

Use [Jujutsu](https://jj-vcs.github.io/jj/) (`jj`) by default, and fall back to `git` only for what jj can't do.
The repository is colocated: `.jj/` and `.git/` sit side by side, so GitHub and every git tool see an ordinary git repository, and jj picks up anything done with `git` on its next command.
To colocate an existing clone, run `jj git init --colocate` in it once; it changes nothing on GitHub.
The rules below hold whichever tool makes the commit.

**Commands.**

| Step | jj (default) | git (fallback) |
| :--- | :--- | :--- |
| Start work from the latest `main` | `jj git fetch`, then `jj new main@origin` | `git fetch`, then `git switch -c <branch> origin/main` |
| Write the commit message | `jj describe -m "<message>"` | `git commit -m "<message>"` |
| Start the next commit | `jj new` | Stage and commit again |
| Name the branch | `jj bookmark create <branch> -r <commit>` | Named when created, above |
| Stay current with `main` | `jj git fetch`, then `jj rebase -o main@origin` | `git fetch`, then `git rebase origin/main` |
| Fold a fix into an earlier commit | `jj absorb`, or `jj squash --into <commit>` | `git commit --fixup <commit>`, then `git rebase --autosquash origin/main` |
| Push the branch | `jj push --bookmark <branch>` | `git push -u origin <branch>` |
| Find the commit that broke something | `jj bisect run --range <good>..<bad> -- <test command>` | `git bisect run <test command>` |

jj doesn't read git's configuration, so it needs your identity and signing key in its own (`jj config edit --user`):

```toml
[user]
name = "Your Name"
email = "you@example.com"  # the email GitHub verifies your signatures against

[signing]
behavior = "drop"  # don't sign while working: jj rewrites commits on almost every command
backend = "ssh"    # or "gpg"
key = "/path/to/your-signing-key.pub"

[revsets]
git-sign-on-push = "~signed() & mine()"

[working-copy]
eol-conversion = "input"  # store text with LF line endings, as .gitattributes asks git to
```

With this, `jj git push` signs every unsigned commit of yours before it leaves the machine, so every commit that reaches GitHub is signed.
Commits made with git are signed by git's own settings, as before.
To check signatures locally, set `signing.backends.ssh.allowed-signers` to the same allowed-signers file as git's `gpg.ssh.allowedSignersFile`.
Push with `jj push`, never plain `jj git push`.
`jj push` is the estate's alias: it runs this repository's pre-push hooks from `.pre-commit-config.yaml`, which run gitleaks, the privacy denylist, and the commit-message check on the commits being pushed, and then runs `jj git push` with the same arguments.
Hallow's jj configuration provides it; on a machine Hallow doesn't manage, copy it from Hallow's `dotfiles/.config/jj/conf.d/estate.toml`.
With git, `scripts/install-hooks.sh` (section 2) installs the same hooks for commit and push.
`eol-conversion` applies only to files jj reads after it is set, so set it before creating or cloning a repository.

**The rules.**

- **Trunk-based strategy.** `main` is the single long-lived trunk. A merge to `main` deploys to production, so `main` must always be green and deployable.
- **Pull requests for every change.** Never push directly to `main`. Work on short-lived topic branches (bookmarks, in jj) from `main` (for example `feat/site-hero`, `fix/csp-font-src`, `docs/domain-transfer`) and merge through a GitHub pull request that passes `check.yml`.
- **Conventional atomic commits.**
  - Every commit is atomic: one coherent, self-contained change that passes all applicable checks on its own.
  - Every subject follows Conventional Commits: `<type>(<scope>): <imperative summary>`. Allowed types: `feat`, `fix`, `sec`, `docs`, `refactor`, `test`, `build`, `ci`, `chore`, `perf`, `revert`. Suggested scopes: `site`, `infra`, `ci`, `dns`, `specs`, `resume`.
- **Conventional pull requests.**
  - Every PR title follows Conventional Commits (`<type>(<scope>): <summary>`).
  - Every PR description states what changed, how it was verified, and confirms that no secrets, account identifiers or server hostnames are included.

**GitHub CLI.**

These `gh` commands run without asking first:

- every `gh issue` command except `gh issue delete` and `gh issue transfer`;
- `gh pr create`, `gh pr checkout`, `gh pr status`, `gh pr checks`, `gh pr view`, and `gh pr list`;
- `gh run list`, `gh run watch`, and `gh run view`.

Every other `gh` command needs the user's approval, each time, before it runs: for example `gh pr merge`, `gh pr edit`, `gh pr comment`, `gh issue delete`, `gh repo`, `gh release`, and `gh api`.
Say what the command will do and wait for a yes; approval for one command never covers the next.


## 4. Canonical Naming and Conventions

- **Stacks.** `VixentecSite` (site, DNS, budget; us-east-1) and `VixentecCiCd` (GitHub OIDC provider and deploy role; deployed once by hand). Nothing else.
- **Deploy role trust.** Only the subject `repo:vixygrey/vixentec-site:environment:production`, audience `sts.amazonaws.com`. The `production` environment allows deploys from `main` only (design §7).
- **Stateful resources are retained.** The hosted zone and site bucket use `removalPolicy: RETAIN`.
- **Theme.** Every colour comes from Estate (`theme/palette.json` in `vixygrey/hallow`), plus `crimson` from the estate artwork; see [`.assets/BRAND.md`](./.assets/BRAND.md). Where the theme may appear follows the estate's [Theme rules](https://github.com/vixygrey/vixygrey/blob/main/.assets/BRAND.md#theme-rules). Hex values appear only once, as custom properties in the stylesheet's `:root` token block; everything else uses `var(--token)`. The only exceptions are places that can't read the stylesheet: the `theme-color` meta tag, the standalone `favicon.svg`, the hero art `img/hero.svg`, and the repository artwork in `.assets/`. `og.png` is rendered from `scripts/og/og.html`, which uses the stylesheet's tokens. Text contrast is at least 4.5:1; `dim` sits on nothing lighter than `panel` (design §3.3).
- **Stylesheet versioning.** The stylesheet name carries a hand-bumped version (`css/site.v3.css`). Any CSS change renames the file and updates every `<link>` (`index.html`, `404.html`) in the same commit (design §5).
- **Markup.** No inline `style` attributes, no `<script>`, one `<h1>`, semantic landmarks, visible focus states, 44 px touch targets, no horizontal scroll at 390 px (REQ-Q1).
- **Third-party actions** are pinned to full commit SHAs (REQ-H4 AC6).

## 5. Copy Integrity

Every word on the page is something Grey can defend in an interview (REQ-C6):

- AWS is recent work, never long-standing expertise.
- No unexplained acronyms, invented metrics, testimonials or client logos.
- Every figure on the page also appears on the résumé (REQ-C5).
- Experience copy sticks to roles, scope and dates.
- Repo cards match each repo's current state (REQ-C3). Do not change copy without being asked; flag it instead.

## 6. Required Checks

Every pull request must pass `check.yml` (design §7):

- **Privacy:** `gitleaks` over full history, the privacy denylist over tracked files and commit messages, and `pre-commit run --all-files`.
- **Site:** `pnpm check` runs Prettier, html-validate (`html-validate:recommended` and `html-validate:prettier`), and stylelint (`stylelint-config-standard`) on `site/`, at the exact versions in `package.json`. Node and pnpm come from `mise.toml`; no JavaScript ships, they are tools only. `pnpm format` fixes the formatting.
- **Infra** (added with `infra/`, T3.3): `npm ci`, `tsc`, Jest CDK assertion tests, `cdk synth`, HTML validation and a link check.

Run `mise trust && mise install && pnpm install` once per clone. Before opening a PR, run `pre-commit run --all-files`, which runs `pnpm check` when the site changed, and, from `infra/`, `npm ci && npm test && npx cdk synth`. Keep workflows clean under `actionlint` and scripts clean under `shellcheck`. Never deploy from a laptop except the one-time `VixentecCiCd` bootstrap.

## 7. Specification Precedence and Reference Map

When documents overlap, precedence is:

1. **[`docs/design.md`](./docs/design.md)** is **normative for implementation**: architecture, CDK constructs, security headers, caching, DNS and domain-move steps, the deploy pipeline.
2. **[`docs/requirements.md`](./docs/requirements.md)** is **normative for acceptance criteria** (`REQ-*`). Design decisions are records in [`docs/decisions/`](./docs/decisions/), which head the hierarchy: the documents follow them.
3. **[`docs/tasks.md`](./docs/tasks.md)** tracks the phased build order. Check a box only when its acceptance criteria pass.
4. **The approved canvas design** is the reference for layout, copy and visual detail, subject to sections 1, 2 and 5 above.
5. **[`docs/overview.md`](./docs/overview.md)** is **high-level narrative context**. Do not copy low-level paths, construct settings or versions into it.

If a change conflicts with the specs, update the spec in the same pull request or stop and ask. Never let code and spec drift apart silently.
