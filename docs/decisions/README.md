# Decision records

Each record captures one design decision: its context, the decision, and its consequences.
Documents cite records by their id, for example "ADR-0001".
An accepted record changes only through a new one that supersedes it.
To add one, copy [0000-template.md](0000-template.md) to the next number and add a row below.

| ADR | Decision | Status |
| :--- | :--- | :--- |
| [0001](0001-record-decisions.md) | VixenTec records its design decisions as numbered ADRs | Accepted |
| [0002](0002-route53-domain.md) | vixentec.com moves from Namecheap to Route 53 Domains, with its hosted zone in Route 53 | Accepted |
| [0003](0003-mail-on-google-workspace.md) | Mail stays on Google Workspace at launch, and a later move off Google stays outside the personal cloud | Accepted |
| [0004](0004-cdk-typescript.md) | The infrastructure is a CDK app written in TypeScript | Accepted |
| [0005](0005-ci-cd-with-oidc.md) | CI/CD from day one: GitHub Actions with OIDC checks every pull request and deploys every merge to main | Accepted |
| [0006](0006-access-logs.md) | CloudFront access logs are on, kept for 7 days, and used only to investigate problems | Accepted |
| [0007](0007-headline-wording.md) | The headline says "Blooded in healthcare IT", not "Old blood" | Accepted |
| [0008](0008-theme-on-the-site.md) | The site's theme lives only in its colours, type, headline, hero art, and the estate projects' names | Accepted |
