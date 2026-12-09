# Example 1: sales enablement SaaS (anonymised)

The original build. The company sells an AI enablement platform (onboarding, practice, coaching) to sales enablement teams at B2B software companies. Customer names, people, prospects and internal IDs have been removed. Accounts in `accounts.csv` are made up.

## The pain

New AEs take months to ramp, and a small enablement team spends its days scheduling sessions, sending reminders and rebuilding programmes instead of improving them. It gets worse when the company hires sellers fast, ships products often, or buys another company.

## Floor

Enablement people ≥ 1, sellers 20 to 1,000, headcount ≤ 20,000, B2B software or tech sales org (a person approves industry fit). Both ceilings came from the ICP description and were marked provisional.

## Segments and plays

| Segment | Sellers | Offer |
|---|---|---|
| Small | 20 to 150, 1 to 3 enablers, no platform | Be their first platform |
| Mid | 150 to 500, lean team | Replace the point tools so a lean team keeps up |
| Enterprise | 500 to 1,000 (the provisional ceiling) | Automate one thing (rep onboarding) alongside what they run |

| | Play 1: ramp cost | Play 2: first platform |
|---|---|---|
| Who | Established enablement team, sales hiring fast | Team of one to three |
| Strongest signals | Aggressive sales hiring, acquisition, launches, new sales leader | First enabler hired, enablement role posted, stretched ratio |
| Contact first | Programme manager, then director | The enabler, then the VP Sales |

If both match, Play 1 wins: ramp cost is a budget conversation, first platform is a category conversation.

## Signals

See `signals.json`. Twelve live signals in phase 1, plus the two human review levels; first-hire and exec-hire signals stayed parked pending a job-change feed, competitive signals until tech-stack data passed a 10-account coverage test, social until a LinkedIn engagement tool was added (it later fed 263 companies).

What we'd keep: the hiring cap (one job post was firing three signals), acquisition only as the acquirer, launches only for software companies, and the human review layer (a sales lead's "work first" list scored 30 and set a Priority tier).

## Running the example

```
python3 ../../tools/score.py --config scoring.json --signals signals.json --accounts accounts.csv --today 2026-12-09 --out scored-example.csv
python3 ../../tools/check_copy.py --rules copy-rules.json --drafts drafts-example.json
```

The scorer prints a warning on this sample: 2 of 7 scored accounts are Hot, which is over a quarter. With 12 rows that's expected. On a real list, that warning means raise the Hot threshold.

Walk-through of one account, Northwind Payroll: enablement role posted 16 October (25) + launch pace increasing (15) + 83 sellers per enabler (8) = 48, Warm, Play 2. Opening line: "Northwind Payroll posted a Sales Enablement Director role on 16 October 2026." That line suits the VP Sales; for a programme manager, the role is their future boss, so the drafter uses the launch instead (see the frameworks).

## Results and channel set-up

- Email: one always-on campaign, 26 warmed mailboxes on secondary domains, 400 sends a day, 150 new leads a day (slightly too many for three steps; see chapter 7), three steps (personalised email, same-thread bump with a second proof point after 3 days, short close after 4 more).
- LinkedIn: one campaign per persona (enablement, sales leaders) per sender, two senders. Invite with no note, DM1 to DM3 in the founder's own voice.
- Replies: watched every 15 minutes, other channel stopped, posted to Slack tagging the inbox owner.
- About 60% of screened companies passed the floor; about 1.2 to 1.7 send-ready contacts per queued company.
