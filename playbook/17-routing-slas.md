# 17. Routing, SLAs and the chase

A signal is worth the most on the day it fires. Most engines leak here: the lead exists, nobody touches it, and the report still counts it as pipeline potential.

## Who gets the lead

Write the rule as a table and build the workflow from it.

| Lead | Owner |
|---|---|
| Signal on an account an AE already owns | That AE |
| Signal on an unowned account, top tier | Round robin to AEs, or to SDRs if AEs are at capacity |
| Signal on an unowned account, lower tiers | SDR backlog |
| Lost deal recycled | SDR recycle queue |
| No owner, or a placeholder owner | SDR, the same day |
| Tiered cold accounts | Round robin to SDRs |

Placeholder owners are a trap. If your CRM assigns unowned accounts to a dummy user, treat that name as "unassigned" in every report.

## Alerts

- One channel per rep. Every new lead posts there with company, person, signal and a link.
- Post only leads that were created. Skip "for your information" noise, or reps mute the channel.

## The chase ladder

| Unworked for | Who owns the lead | What happens |
|---|---|---|
| 2 days | SDR | Posts to the SDR chase channel. The channel must be empty by end of day |
| 3 days | AE | Posts to the AE chase channel. The manager asks the AE why |
| 6 days | Anyone | Escalates to sales leadership and the lead is reassigned to an SDR |

"Unworked" means no logged call, email or LinkedIn touch since the lead was created. Pick the numbers that fit your sales cycle. Ours were deliberately short.

## The daily check

One person, or an AI operator ([24](24-ai-operator.md)), runs this every morning. Read only.

1. Read the last week of chase and new-lead alerts.
2. Find each lead in the CRM and check for real activity since the alert.
3. Drop anything booked or disqualified.
4. Send the manager one short message: who to nudge, which lead, how many days, the next action.

Rules for the next action:

- Lead owned by an SDR: work it today.
- Lead owned by an AE and it looks real: ask the AE.
- Lead in the six-day channel: reassign to an SDR.
- Lead looks like junk: send to the disqualify check.

## Speed

- Product sign-ups and hand-raises: call the same day.
- Awareness signals: this week, in priority order.
- Never let the queue age silently. Report "signals still unworked" every week, by owner, and say what will be redistributed ([23](23-attribution-reporting.md)).

## Keep a person in the loop

Automation routes, reminds and drafts. A person approves messaging, patterns and anything sent in someone's name. Sellers hold context from past conversations that no system has.

## Fill in

Add `owner_rule`, `sla_days` and `chase_channel` for each row in [`templates/lead-source-register.csv`](../templates/lead-source-register.csv).
