# AGENTS.md

Guidance for AI coding agents working in this repository.
People should start with the [README](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), and the decision records in [docs/decisions/](docs/decisions/); this file is the short version for agents.

## What this project is

The source and infrastructure for [vixentec.com](https://vixentec.com): a single static page for Grey and VixenTec LLC, with its web and PDF résumé, hosted on S3 and CloudFront in a VixenTec-only AWS account.

**Current status: early development.**
Phase 1 is done, Phase 2 is under way, and nothing is deployed.
The page and the résumé are in `site/`; the AWS infrastructure in `infra/` comes in Phase 3 ([docs/tasks.md](docs/tasks.md)).

## Read before you change anything

| If you are changing... | Read first |
| :--- | :--- |
| Anything | The index in [docs/decisions/](docs/decisions/), and the estate-wide rules in [Muniment's decision records](https://github.com/vixygrey/muniment/tree/main/docs/decisions) |
| A design choice | The relevant record in [docs/decisions/](docs/decisions/) |
| Implementation: architecture, CDK constructs, security headers, caching, DNS and domain-move steps, the deploy pipeline | [docs/design.md](docs/design.md), which is normative for it |
| What the site and its hosting must do | The area in [docs/requirements/](docs/requirements/README.md) (IDs such as `CONTENT-1`), normative, in the format Muniment's [requirement-areas](https://github.com/vixygrey/muniment/blob/main/docs/decisions/requirement-areas.md) sets out |
| Any page copy, user-facing text, or wording a model reads | [Copy integrity](#copy-integrity), the [Theme rules](#theme-rules), and [.assets/BRAND.md](.assets/BRAND.md) |
| Layout, copy, or visual detail | The approved canvas design, subject to the security, privacy, and copy rules here |
| Anything that could reveal the account or the server | [Public repository privacy](#public-repository-privacy-and-the-server-boundary) |

Add a row whenever a decision record governs a specific area of the code.

## Document hierarchy

Documents are layered; derived documents must never contradict their sources.

1. `docs/decisions/<topic>.md`, and the estate-wide records in Muniment: design decisions, recorded only above the threshold in Muniment's [decision-records](https://github.com/vixygrey/muniment/blob/main/docs/decisions/decision-records.md).
   **A changed decision is rewritten in place**, after the maintainer approves its decision paragraph in the issue, with a dated History line that links the last commit holding the old text.
2. [docs/requirements/](docs/requirements/README.md) (the requirement areas, each requirement with its `Check:`) and [docs/design.md](docs/design.md) (implementation), both normative.
3. [docs/tasks.md](docs/tasks.md): the phased build order. Check a box only when its acceptance criteria pass.
4. [docs/overview.md](docs/overview.md): high-level narrative context. Do not copy low-level paths, construct settings, or versions into it.

Behavior changes start in the documents. Code follows.
When you change a source document, update every derived document **in the same change**.
If a change conflicts with the specs, update the spec in the same pull request or stop and ask; never let code and spec drift apart silently.

## Writing style

- **One sentence per line** in prose, so diffs stay readable.
- State targets as targets and measurements as measurements. Never present an unmeasured figure as a result.
- Put costs and limitations next to the feature they belong to. Be candid about weak spots.
- Plain, direct language. Avoid "magic", "seamless", "simply", "just", and "AI-powered".
- Every themed word has a plain meaning nearby, and the [Theme rules](#theme-rules) below decide where the theme may appear.

## Theme rules

VixenTec is a room in the estate, the shared theme across [vixygrey](https://github.com/vixygrey)'s repositories; each repository is a room in it.
Where the theme may and may not appear is set once for every room, in the [Theme rules](https://github.com/vixygrey/muniment/blob/main/.assets/BRAND.md#theme-rules) of the estate's master guide, which Muniment keeps (Muniment's [brand-guide](https://github.com/vixygrey/muniment/blob/main/docs/decisions/brand-guide.md)).
Follow them, and change them in the master guide, never with a copy here.
VixenTec adds one stricter rule of its own ([theme-on-the-site](docs/decisions/theme-on-the-site.md)):

- The site follows the Estate colour palette. The theme lives in the colours, the type, the headline, the hero art, and the estate projects' own names. Everything else on the page is plain business copy.

The palette, the tokens, and the voice are in [.assets/BRAND.md](.assets/BRAND.md).

## Security and privacy

- **Privacy and security are the #1 priority at all times.** Every CDK construct, IAM policy, response header, DNS record, workflow and line of page markup defaults to least privilege, defense in depth and zero third-party exposure.
- **No hacks or workarounds.** Do not loosen the CSP, add `'unsafe-inline'`, widen the deploy role's trust or permissions, make the bucket public, skip or disable a CI check, or leave "fix later" shortcuts. If something needs extra engineering to work under the security constraints (for example a style that seems to need an inline attribute, or a deploy step that seems to need broader IAM), build the proper solution.

## Public repository privacy and the server boundary

This repository is **public**. Nothing committed to Git, written in a commit message or put in a pull request may compromise VixenTec's AWS account, Grey's privacy, or the separate self-hosted cloud:

- **Zero secrets or keys.** Never commit AWS access keys, tokens, DKIM private material, auth/EPP codes or any credential. GitHub Actions authenticates through OIDC; no long-lived AWS keys exist anywhere, GitHub secrets included (DELIVERY-3, DELIVERY-11).
- **Zero account-identifying data.** Never commit real AWS account IDs, Route 53 hosted zone IDs, role ARNs, distribution IDs or bucket names. Account-specific values come from the deploy environment (the role ARN is a GitHub `production` environment variable) or are resolved at synth/deploy time. Examples, docs and tests use placeholders such as `123456789012`, `Z00000000000000000000` and `E0000000000000`.
- **The server boundary is absolute (HOSTING-3 to HOSTING-5, HOSTING-13).** Never name, link or reference the self-hosted server's hostnames, IPs or domains anywhere in this repo: page copy, DNS records, docs, tests, commits or PRs. No record in the vixentec.com zone may point at the personal cloud. The two share no hosts, accounts or credentials.
- **Personal data.** The only contact details that may appear are the public ones on the page: the vixentec.com address in its contact section, and `github.com/vixygrey`. The page writes that address as HTML character references, so it is never written in plain text anywhere else in the repository, other than inside `resume.pdf` and in `site/.well-known/security.txt`, which must give a real address. Never commit a phone number, street address or personal email address, including inside `resume.pdf` or its metadata (RESUME-1 to RESUME-4).
- **The server denylist.** The server's hostnames live only in the local `.git/info/privacy-denylist` and the `PRIVACY_DENYLIST` repository secret. Never write them into a tracked file, a test fixture, a commit message or a log, not even to test the check.
- **Public logs.** Workflow logs are public. Never echo secrets, environment variables or AWS identifiers in a workflow. Never use `pull_request_target`. The budget alert address comes from the `BUDGET_ALERT_EMAIL` environment variable, never the repo.
- **Gitignore enforcement.** `cdk.out/`, `cdk.context.json`, `node_modules/`, `.env*`, local AWS profiles and OS cruft (`.DS_Store`) stay gitignored. Check `git status` before staging.
- **Pre-commit and CI guards.** Run `scripts/install-hooks.sh` once per clone before committing. It installs the hooks (`.pre-commit-config.yaml`: file hygiene, `gitleaks` with `.gitleaks.toml`, `editorconfig-checker`, `shellcheck` on the shell scripts, `actionlint` on the workflows, a check that every action is pinned to a commit SHA, the privacy denylist, and a Conventional Commits check) and creates the local denylist. They run before each git commit and again on every commit being pushed, where each commit's files and message are checked as that commit has them. Never bypass hooks with `--no-verify`. Every PR must pass the `check.yml` jobs: full-history `gitleaks`, the denylist, the pre-commit hooks, the Markdown lint, and the infra checks (see [Checks](#checks)).

## The page stays static

Plain HTML and CSS: no client-side JavaScript, no framework, no build step for `site/`, no third-party requests (fonts are self-hosted), no analytics, cookies or local storage (PRIVACY-1 to PRIVACY-2, PRIVACY-3 to PRIVACY-4, SECURITY-4 to SECURITY-6).

## Infrastructure: stacks and deploy trust

- **Stacks.** `VixentecSite` (site, DNS, budget; us-east-1) and `VixentecCiCd` (GitHub OIDC provider and deploy role; deployed once by hand). Nothing else.
- **Deploy role trust.** Only the subject `repo:vixygrey/vixentec-site:environment:production`, audience `sts.amazonaws.com`. The `production` environment allows deploys from `main` only (design §7).
- **Stateful resources are retained.** The hosted zone and site bucket use `removalPolicy: RETAIN`.
- **Third-party actions** are pinned to full commit SHAs (DELIVERY-6).

## Site conventions

- **Palette tokens.** Every colour comes from Estate (`theme/palette.json` in `vixygrey/hallow`), plus `crimson` from the estate artwork; see [`.assets/BRAND.md`](./.assets/BRAND.md). Where the theme may appear follows the estate's [Theme rules](https://github.com/vixygrey/muniment/blob/main/.assets/BRAND.md#theme-rules). Hex values appear only once, as custom properties in the stylesheet's `:root` token block; everything else uses `var(--token)`. The only exceptions are places that can't read the stylesheet: the `theme-color` meta tag, the standalone `favicon.svg`, the hero art `img/hero.svg`, and the repository artwork in `.assets/`. `og.png` is rendered from `scripts/og/og.html`, which uses the stylesheet's tokens. Text contrast is at least 4.5:1; `dim` sits on nothing lighter than `panel` (design §3.3).
- **Stylesheet versioning.** The stylesheet name carries a hand-bumped version (`css/site.v3.css`). Any CSS change renames the file and updates every `<link>` (`index.html`, `404.html`) in the same commit (design §5).
- **Markup.** No inline `style` attributes, no `<script>` or `<style>`, no event handlers or `javascript:` URLs (`scripts/check-markup.py` enforces these), one `<h1>`, semantic landmarks, visible focus states, 44 px touch targets, no horizontal scroll at 390 px (QUALITY-1 to QUALITY-2).

## Copy integrity

Every word on the page is something Grey can defend in an interview (COPY-2 to COPY-6):

- AWS is recent work, never long-standing expertise.
- No unexplained acronyms, invented metrics, testimonials or client logos.
- Every figure on the page also appears on the résumé (CONTENT-9, COPY-1).
- Experience copy sticks to roles, scope and dates.
- Repo cards match each repo's current state (CONTENT-5 to CONTENT-7). Do not change copy without being asked; flag it instead.

## Do it right the first time

Quality is not traded for speed or effort in this repository.
The correct solution is the only acceptable solution, however much work it takes.

- **No hacks, workarounds, or shortcuts.** Fix the root cause, not the symptom.
- **No deferred correctness.** Do not leave `TODO`, `FIXME`, or "temporary" code that papers over a known problem. If something is out of scope, it gets its own issue, and the current change stays correct without it.
- **Never silence a signal.** Do not disable, skip, or weaken tests, lints, CI checks, or compiler warnings to get a change through. A suppressed lint needs a comment explaining why the lint is wrong in that exact place.
- **Never swallow errors.** No ignored results, empty catch-alls, or fallbacks that hide a failure.
- **No special cases to pass a test.** Tests verify behavior; code never detects or bends around them.
- **Fix the design when the design is wrong.** If the right solution conflicts with a decision record, stop, write a new record first, then implement.
- **If the right fix is bigger than the task, say so.** Stop, explain what the correct solution requires, and get agreement to widen the scope. Do not ship a smaller workaround in its place.
- Effort, time, and the size of a diff are never reasons to choose a lesser solution. When in doubt, ask rather than compromise.

## Version control

Use `git`, and no other version control tool.

### Commands

| Step | Command |
| :--- | :--- |
| Start work from the latest `main` | `git fetch`, then `git switch -c <branch> --no-track origin/main` |
| Commit | Stage the change, then `git commit` |
| Stay current with `main` | `git fetch`, then `git rebase origin/main` |
| Fold a fix into an earlier commit | `git commit --fixup <commit>`, then `git rebase --autosquash origin/main` |
| Push the branch | `git push -u origin <branch>` |
| Push it again after a rebase | `git push --force-with-lease` |
| Find the commit that broke something | `git bisect start <bad> <good>`, then `git bisect run <test command>` |

Every commit must be signed, so set up signing once on each machine (`git config --global --edit`):

```gitconfig
[user]
    name = Your Name
    email = you@example.com  # the email GitHub verifies your signatures against
    signingkey = /path/to/your-signing-key.pub

[gpg]
    format = ssh  # or "openpgp"

[commit]
    gpgsign = true

[tag]
    gpgsign = true
```

Install the hooks once in each clone, before the first commit: `scripts/install-hooks.sh` (see [Public repository privacy](#public-repository-privacy-and-the-server-boundary)).
They run gitleaks, the privacy denylist, and the commit-message check, among others, before each commit and on the commits being pushed before each push.
Cloning doesn't install them, and without them nothing checks your commits before they leave your machine.
Never skip them with `--no-verify`.

### Trunk-based development

- `main` is the trunk. A merge to `main` deploys to production, so `main` must always be green and deployable: it builds, every check passes, and the docs are consistent.
- All work happens on short-lived branches cut from the latest `main`, merged back within a day or two.
- Name branches `<type>/<issue-number>-<short-slug>`, for example `feat/12-site-hero` or `docs/15-domain-transfer`.
- Rebase on `main` to stay current; never merge `main` into a branch. Never push directly to `main`; every change lands through a pull request that passes `check.yml`.
- Every change lands through a pull request, without squashing, so each atomic commit reaches `main` intact.
  It lands as a merge commit of a branch that is up to date with `main`, as [Pull requests](#pull-requests) describes.
- Every commit is signed with a key on its author's GitHub account.
- Unfinished capabilities stay unwired from user-facing surfaces (not registered as commands, tools, or config keys) until they are done.

### Issue before code

Every change, including documentation, starts with a GitHub issue.

1. **Open or find the issue first.** File it with the form that fits: Grievance (bug report), Petition (feature request), or Writ (planned work). It states the problem, why it matters, the acceptance criteria, and the decision records it touches.
2. **Agree on the approach** in the issue when the change involves a design choice, before writing code.
3. **Branch from `main`** using the issue number in the branch name.
4. **Link everything back:** commits reference the issue in a `Refs: #N` footer, and the pull request closes it with `Closes #N`.

If you cannot create or find an issue, stop and ask a human to create one. Do not start the work without it.
The one exception is Dependabot's update pull requests, which describe themselves.

### Atomic commits

- One logical change per commit. Every commit builds, passes lint, and passes all tests on its own, so bisecting always works.
- Documents and the code that implements them go in the same commit when they change together.
- Separate refactors from behavior changes: the refactor commit first, then the change.
- Fold fixes into the commit they belong to before opening a pull request, so no `wip` or `address review` commits reach `main`.
- Never commit secrets, credentials, or generated build output.

### Conventional Commits

Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<optional scope>): <imperative summary, lowercase, no period>

<body: what changed and why, wrapped at 72 columns>

Refs: #<issue>
```

- **Types:** `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `revert`, and `sec` for a change made for security, such as a fix for a vulnerability or a hardening.
- **Scopes:** `site`, `infra`, `ci`, `dns`, `docs`, or `resume`, or a document area such as `decisions`.
- **Breaking changes:** add `!` after the type or scope, and a `BREAKING CHANGE:` footer describing the migration.
- **Merge commits** keep GitHub's default message, "Merge pull request #N from <branch>", and are the one exception: changelog tools skip them, so each change is counted once, from its own commits.

Subjects stay under 100 characters; `scripts/check-commit-msg.sh` checks the format and the types at commit time and at push time.

### Pull requests

- **Title:** a Conventional Commit summary.
- **Body:** `Closes #N`; what changed and why; the decision records affected; how it was verified (tests, lint, manual checks); any follow-up issues opened; and confirmation that no secrets, account identifiers, or server hostnames are included. The pull request template has a heading for each, and a Privacy checkbox.
- **Size:** small enough to review in one sitting.
- **Land** with GitHub's **Create a merge commit** button, the only merge method the repository allows:
  1. Rebase the branch on the current `main`, so the merge commit holds the same files CI tested.
     Never use the **Update branch** button to merge `main` into the branch.
  2. Wait for every required check to pass on the head commit.
  3. The maintainer merges it, with GitHub's default message.
     The branch's commits land unchanged, with their hashes and their authors' signatures, and GitHub signs the merge commit.
- **Why merge commits.** GitHub's "Rebase and merge" rewrites each commit and can't sign the result, and "Squash and merge" signs with GitHub's key and lands one commit in place of the atomic ones.
  A merge commit keeps both, with no bypass of the rules on `main`, so GitHub enforces every one of them.
- **The cost.** History on `main` isn't linear.
  Use `git log --first-parent` to see one line for each pull request, and `git bisect --first-parent` to find the pull request that broke something before the commit.
  The rules on `main` can't refuse merge commits, so `check.yml`'s privacy denylist job refuses a pull request that contains one.

### GitHub CLI

These `gh` commands run without asking first:

- every `gh issue` command except `gh issue delete` and `gh issue transfer`;
- `gh pr create`, `gh pr checkout`, `gh pr status`, `gh pr checks`, `gh pr view`, and `gh pr list`;
- `gh run list`, `gh run watch`, and `gh run view`.

Every other `gh` command needs the user's approval, each time, before it runs: for example `gh pr merge`, `gh pr edit`, `gh pr comment`, `gh issue delete`, `gh repo`, `gh release`, and `gh api`.
Say what the command will do and wait for a yes; approval for one command never covers the next.

## Checks

```sh
mise trust && mise install && pnpm install   # once per clone, for the site checks
scripts/install-hooks.sh                     # once per clone: the hooks and the local denylist
pre-commit run --all-files                   # every hook, including `pnpm check` when the site changed
rumdl check .                                # the Markdown, with the estate's rules in .markdownlint.jsonc
pnpm check                                   # Prettier, html-validate, and stylelint on site/
scripts/check-links.py                       # every local link and asset in site/ resolves
scripts/check-markup.py                      # nothing the CSP blocks, and one stylesheet version
scripts/check-links.py --external            # every external link answers without a redirect (needs the network)
scripts/check-security-txt.py                # security.txt follows RFC 9116 and isn't about to expire
scripts/check-action-pins.py                 # every `uses:` in the workflows is pinned to a commit SHA
hedgewitch tend                              # decision records and requirement areas, with the Hedgewitch release check.yml pins
```

Run them before every pull request; `check.yml` runs the same checks on every pull request, every push to `main`, and every Monday (design §7):

- **Privacy:** `gitleaks` over full history, the privacy denylist over tracked files and commit messages, and `pre-commit run --all-files`.
- **Markdown:** `rumdl check .` lints every Markdown file with the estate's shared rules in `.markdownlint.jsonc`, every rule but line length (Muniment's [linting-and-formatting](https://github.com/vixygrey/muniment/blob/main/docs/decisions/linting-and-formatting.md)). Install the rumdl release `check.yml` names; `rumdl fmt <file>` fixes most of what it reports.
- **Site:** `pnpm check` runs Prettier, html-validate (`html-validate:recommended` and `html-validate:prettier`), and stylelint (`stylelint-config-standard`) on `site/`, at the exact versions in `package.json`. Node and pnpm come from `mise.toml`; no JavaScript ships, they are tools only. `pnpm format` fixes the formatting.
- **Links:** `scripts/check-links.py` checks that every local `href`, `src` and `srcset` in `site/`'s HTML, and every `url()` and `@import` in its CSS, names a file in `site/`, and that every `#fragment` names an `id` on its page. A link to the site's own origin, `https://vixentec.com/…`, including `og:url` and `og:image`, names a file in `site/` and is checked the same way. Other external links aren't checked on pull requests, because an outside site can fail for reasons no change caused.
- **Markup:** `scripts/check-markup.py` fails on anything in `site/`'s HTML or SVG that the CSP would block: a `<script>` or `<style>` element, an `on…=` event handler, a `style=` attribute, or a `javascript:` URL. It also fails unless every page links exactly one stylesheet, the same `/css/site.vN.css`.
- **External links:** `external-links.yml` runs `scripts/check-links.py --external` every Monday and by hand. It requests every external link without following redirects, since a redirect usually means the page moved, and opens an issue titled "External links are broken or redirected" (or comments on the open one) when any fails, closing it once every link resolves. GitHub turns off a public repository's scheduled workflows after 60 days without activity; turn the schedule back on in the Actions tab if that happens.
- **security.txt:** `scripts/check-security-txt.py` checks `site/.well-known/security.txt` against RFC 9116, and fails when `Expires` is less than 30 days or more than a year away. `check.yml` also runs every Monday, so it fails before the file expires even when nothing changes. GitHub turns off a public repository's scheduled workflows after 60 days without activity; turn the schedule back on in the Actions tab if that happens.
- **Decision records and requirement areas:** `hedgewitch tend` checks them against Muniment's formats, with the Hedgewitch release `check.yml` pins (Muniment's [ci](https://github.com/vixygrey/muniment/blob/main/docs/decisions/ci.md)); on pull requests it also checks the change against `main`.
- **Infra** (added with `infra/`, T3.3): `npm ci`, `tsc`, Jest CDK assertion tests, `cdk synth`, HTML validation and a link check.

Workflows stay clean under `actionlint`, with every `uses:` pinned under `scripts/check-action-pins.py`, and shell scripts under `shellcheck`; all three run as pre-commit hooks, so the `pre-commit hooks` job enforces them.
Once `infra/` exists, also run `npm ci && npm test && npx cdk synth` from it.
Never deploy from a laptop except the one-time `VixentecCiCd` bootstrap.

## When you're unsure

- If a request conflicts with an accepted decision, stop and say so instead of quietly diverging.
- If a feature might fall outside the project's scope, ask before building it.
- Prefer a smaller, complete change over a larger, partial one, but never a smaller incorrect one.
