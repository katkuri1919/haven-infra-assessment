# ASK.md

Fill this in before you write any B2 code.

List up to five questions you would ask the product owner about B2 (the access check and the
cost-tagging check). Next to each one, write the assumption you'll build on until you get an
answer.

| # | Question | Assumption I'll make |
# ASK.md

Before implementing B1, these are the questions I would ask the product owner and the assumptions I will use until I receive answers.

| # | Question | Assumption I'll make |
|---|---|---|
| 1 | Should Property Managers access screening reports belonging to every property under their landlord account? | Yes. Access is based on matching `landlord_account_id`, not an individual property ID. |
| 2 | What should happen if the Tenant or Property associated with a ScreeningReport cannot be found? | Deny access by default (fail closed). |
| 3 | Should other user roles, such as tenants or landlord account administrators, be supported by this access check? | This function currently supports PropertyManager actors only. Other roles are outside its scope. |
| 4 | Should the cost-tag check validate resources being deleted or read, as well as created or updated resources? | Check only resources whose actions include `create` or `update`; skip pure deletes, reads and no-op changes. |
| 5 | How should the cost-tag check handle provider default tags and repeated execution against the same plan? | Use `tags_all` when present, otherwise `tags`. The check should be deterministic and produce the same result without duplicate findings when rerun against an unchanged plan. |