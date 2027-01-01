# Security policy

## Status and supported versions

vixentec.com is not deployed yet: the page is built in `site/`, and the AWS infrastructure arrives with the [Infrastructure milestone](https://github.com/vixygrey/vixentec-site/milestone/2).
Until then, reports are about the code, configuration, and design in this repository.
Only `main` is supported, because a merge to `main` is what will deploy the site.

## Reporting a vulnerability

Report vulnerabilities privately, through GitHub's [private vulnerability reporting](https://github.com/vixygrey/vixentec-site/security/advisories/new).
Do not open a public issue, pull request, or discussion for a suspected vulnerability.
If you can't use GitHub, the site's `/.well-known/security.txt` gives an email contact.

A useful report says what the problem is, which commit or URL it affects, how to reproduce it, and what an attacker gains.
If an AI tool helped you find or write it up, confirm the problem yourself first and include a working reproduction.

## What to expect

VixenTec is maintained by one person, so these are targets, not guarantees:

- an acknowledgement within 7 days;
- a fix prepared privately, landed, then published as a GitHub security advisory that credits you unless you prefer otherwise.

If you hear nothing after 7 days, follow up on the advisory.

## Scope

The site promises to be static, private, and separate from everything else Grey runs ([docs/specs/](docs/specs/README.md)).
In scope is anything that breaks those promises:

- the page tracking visitors, setting cookies or storage, or making a request to a third party (PRIVACY-1 to PRIVACY-2, PRIVACY-3 to PRIVACY-4);
- missing or weakened HTTPS, security headers, or Content Security Policy (SECURITY-1 to SECURITY-2, SECURITY-4 to SECURITY-6, DNS-1);
- reaching the S3 bucket directly, or changing what the site serves, without going through the deploy pipeline (SECURITY-7 to SECURITY-8);
- the vixentec.com zone letting a certificate authority other than Amazon issue for the domain, or letting mail be spoofed as it (DNS-2 to DNS-4), or holding a name someone else can take over;
- the deploy pipeline: a GitHub Actions workflow that a pull request can abuse, a deploy role that trusts more than the `production` environment, or a way to put a commit on `main` without a pull request that passes every required check (DELIVERY-1 to DELIVERY-8);
- a secret, an AWS account identifier, or personal contact details in the repository, its history, or its public workflow logs (DELIVERY-1 to DELIVERY-8).

Out of scope: vulnerabilities in AWS, GitHub, or browsers themselves, which go to their own vendors; denial of service by traffic volume; and anything that needs control of the maintainer's machine or accounts already.

## Dependencies and scanning

No JavaScript ships to visitors; Node and pnpm are used only for the site checks.
Every pull request and every push to `main` runs `gitleaks` over the full history and the privacy denylist ([AGENTS.md](AGENTS.md#checks)).
Third-party actions are pinned to full commit SHAs, and Dependabot keeps npm packages, actions, and pre-commit hooks current after a 7-day cooldown, which security updates skip.
