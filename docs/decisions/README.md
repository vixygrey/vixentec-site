# Decision records

Each file records VixenTec's current decision on one topic, in the format Muniment's [decision-records](https://github.com/vixygrey/muniment/blob/main/docs/decisions/decision-records.md) sets out.
The rules every repository on the estate follows are estate-wide and live in [Muniment's decision records](https://github.com/vixygrey/muniment/tree/main/docs/decisions); VixenTec keeps no copy.
Write a record only for a decision above the threshold that record sets: copy [_template.md](_template.md) to `<topic>.md`, then run `hedgewitch tend --index` to write its row in the table below, which Hedgewitch generates.

<!-- tend:topics -->

| Topic | Area | Scope | Status |
| :--- | :--- | :--- | :--- |
| [Access logs](access-logs.md) | privacy | repo | Accepted |
| [Infrastructure as code](cdk-typescript.md) | hosting | repo | Accepted |
| [CI/CD](ci-cd-with-oidc.md) | delivery | repo | Accepted |
| [Headline wording](headline-wording.md) | content | repo | Accepted |
| [Mail](mail-on-google-workspace.md) | hosting | repo | Accepted |
| [Domain registration and DNS](route53-domain.md) | hosting | repo | Accepted |
| [Static hosting](static-hosting.md) | hosting | repo | Accepted |
| [Theme on the site](theme-on-the-site.md) | content | repo | Accepted |

<!-- /tend:topics -->

## Former numbers

VixenTec's numbered records, and the topic each now lives in.
Each link in the first column is the record's last text.

| Former record | Topic |
| :--- | :--- |
| [ADR-0001](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0001-record-decisions.md) | Muniment's [decision-records](https://github.com/vixygrey/muniment/blob/main/docs/decisions/decision-records.md), estate-wide |
| [ADR-0002](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0002-route53-domain.md) | [Domain registration and DNS](route53-domain.md) |
| [ADR-0003](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0003-mail-on-google-workspace.md) | [Mail](mail-on-google-workspace.md) |
| [ADR-0004](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0004-cdk-typescript.md) | [Infrastructure as code](cdk-typescript.md) |
| [ADR-0005](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0005-ci-cd-with-oidc.md) | [CI/CD](ci-cd-with-oidc.md) |
| [ADR-0006](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0006-access-logs.md) | [Access logs](access-logs.md) |
| [ADR-0007](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0007-headline-wording.md) | [Headline wording](headline-wording.md) |
| [ADR-0008](https://github.com/vixygrey/vixentec-site/blob/652ca2443520d02c9c971563a8c406d3a1ff34b0/docs/decisions/0008-theme-on-the-site.md) | [Theme on the site](theme-on-the-site.md) |
