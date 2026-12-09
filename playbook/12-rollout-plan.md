# 12. Rollout plan

From a blank page to an always-on system in about six weeks, with a person approving at each gate. Move faster if you already have the data tools; don't skip the gates.

## Week 0: define (2 to 3 sessions)

- [ ] Fill in [`templates/company-profile.md`](../templates/company-profile.md) with someone who takes sales calls
- [ ] Pain statement in the customer's words
- [ ] Floor rules, segments, two or three plays
- [ ] Exclusion list: customers, open deals, competitors, partners
- [ ] First signal list: 5 to 8 live, the rest parked ([`templates/signals.json`](../templates/signals.json)), each with a row in the signal register ([`templates/signal-register.csv`](../templates/signal-register.csv))
- [ ] Title dictionary v1 for each persona ([`templates/personas.json`](../templates/personas.json))
- [ ] Unit costs for each tool, from the vendors' pricing pages, in dollars
- [ ] Buy the sending domains and start mailbox warm-up now: it takes two to four weeks

**Gate:** the founder or sales lead signs off the plays and the floor.

## Week 1: manual test on 30 accounts

- [ ] Pick 30 accounts: 10 customers, 10 lost deals or poor fits, 10 unknowns (leave `is_customer` blank on this test copy, or the customers come out Excluded)
- [ ] Collect the floor fields and signals by hand or with one-off API calls
- [ ] Score them with [`tools/score.py`](../tools/score.py)
- [ ] Check: do customers pass the floor? Do poor fits fail? Is the distribution sane (no more than a quarter Hot)?
- [ ] If you plan to call: test mobile coverage on 50 real contacts. Under about 50%, fix the phone source before hiring a caller
- [ ] Adjust thresholds and weights, bump the version, re-score

**Gate:** the ranking looks right to someone who knows the accounts.

## Week 2: copy

- [ ] Write the brief format and the draft prompt ([`templates/email-prompt.md`](../templates/email-prompt.md))
- [ ] Draft emails for 20 contacts at the top accounts
- [ ] Run [`tools/check_copy.py`](../tools/check_copy.py), then read every draft
- [ ] Write the LinkedIn DM1 to DM3 in your own voice
- [ ] Have a salesperson mark each draft send or fix, with a reason, and turn the reasons into rules

**Gate:** a person approves the copy and the first recipients. Send the first small batch by hand (LinkedIn, or email from mailboxes that have finished warming).

## Weeks 3 and 4: build the pipeline

- [ ] Account table: sources in, exclusions, industry approval, floor (fail fast), filters, signals, score, opening line
- [ ] Contacts table: persona roles per account, find person, find email, domain check, draft, rule check, review, Send Ready
- [ ] Every paid column gated; auto-run off
- [ ] 5-row test against values you know, then 50 rows
- [ ] Sending: warm-up finished, campaigns created, LinkedIn senders connected
- [ ] Push scripts with every guard from [08](08-always-on-ops.md), with a dry-run mode

**Gate:** dry run shows who would be sent and why each held row was held. A person approves the first automated batch.

## Week 5: always-on

- [ ] Auto-run on, one table at a time
- [ ] Daily schedule on (sync, warm routing, email push, LinkedIn push)
- [ ] Reply watcher every 15 minutes, with Slack alerts tagging inbox owners
- [ ] Weekly checks in the calendar
- [ ] Runbook written ([`templates/runbook.md`](../templates/runbook.md))

## Week 6 onward: learn

- [ ] Weekly funnel numbers
- [ ] Review cycle every 2 to 4 weeks ([10](10-measurement.md))
- [ ] Add warm sources (website visitors, LinkedIn engagement) once cold outbound works
- [ ] Spend audit once the first version is stable ([09](09-spend-control.md))
- [ ] Hire or assign a caller once the queue holds a week of Hot accounts
