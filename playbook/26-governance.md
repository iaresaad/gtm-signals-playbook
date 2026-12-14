# 26. Governance: data, consent and what leaves the building

Not legal advice. This is the checklist we worked to. Get your own counsel for your markets.

## Method is portable. Data is not

| Yours to publish, with approval | Never leaves the company |
|---|---|
| The method, the chapter structure, the templates | Customer, prospect and contact data |
| Scoring logic with your signals renamed | Deal names and values |
| Lessons, described without names | Call recordings and transcripts |
| Tools that read config files | Internal results and targets |

- Keep the full internal version in a private repo.
- Publish a cleaned version only after a named leader approves it. Record who and when.
- Real numbers live in a gitignored file (`*.local.*`), dated.
- Anonymise examples, then read them once more for anything that identifies a company.

## Consent and contact rules

| Area | Check |
|---|---|
| Cold email | Rules differ by country and by whether the address is a business or a person. Know which apply to each market you send to |
| Enriched contacts | Someone who engaged publicly did not give you an email address. Decide what you may do with one you bought |
| Opt-outs | One suppression list across every tool, checked before every send ([8](08-always-on-ops.md)) |
| Calls | Do-not-call lists, and recording consent where the law requires it |
| LinkedIn | Automation is against some platform terms and accounts get restricted. Respect daily caps, and never run a tool on an account without its owner's approval |
| Data retention | How long you keep people who never replied |

## Access

- Read-only scopes wherever a tool only needs to read.
- Keys in `.env`, never in the repo.
- A person signs in. Automation does not hold passwords.
- A log of every automated action: who, what, when, why ([0](00-principles.md), rule 10).

## Before you publish anything

- [ ] No company, customer, prospect or person can be identified
- [ ] No internal number, target or deal value
- [ ] No verbatim call or email content from a real prospect
- [ ] Examples are labelled as anonymised or made up
- [ ] A named leader has approved it, with the date

## Fill in

Add the approver, date and scope to [`templates/decision-log.md`](../templates/decision-log.md) each time something is published.
