# GTM Signals Playbook

A system for finding the companies that have the problem your product solves, ranking them by evidence, reaching the right people with a dated reason, and running it every week without a person babysitting it.

It was built and run in production for a B2B SaaS company selling to sales enablement teams: several hundred companies screened, 263 more pulled in from people engaging with the category on LinkedIn, 26 sending mailboxes, two LinkedIn senders, and replies routed to Slack. Everything company-specific has been taken out. What's left is the method, the templates, and two small tools.

## Who this is for

- A founder or first GTM hire who wants outbound that isn't a spray of lookalike lists.
- An agency or operator who builds signal-based outbound for clients and wants one repeatable method.
- An SDR leader who wants a calling queue where every row says why to call now.

You need: a product with a clear pain, a few customers you can learn from, and a budget for data (Clay, a people-data API, a search API) and sending (an email tool and a LinkedIn tool). Rough costs are in [09-spend-control](playbook/09-spend-control.md).

## How it works, in one paragraph

Every week, new candidate companies come in from discovery searches, job postings and people engaging with your category online. Each one goes through a **floor** (pass or fail: is this even a possible customer?), then **filters** (no points: which play and which pitch?), then **signals** (points: what evidence says they have the problem now?). Points add up to a score, capped so one fact can't count three times. The top accounts get two or three contacts each, chosen by persona. An AI drafts a message from a brief that holds only checked, dated facts; formulas check the draft against hard rules; a second AI reviews it like a sales manager would. Approved contacts go to email and LinkedIn. A reply on one channel stops the other and posts to Slack, tagging whoever owns that inbox.

## Read in this order

| # | File | What you get |
|---|---|---|
| 0 | [Principles](playbook/00-principles.md) | The ten rules the whole system rests on |
| 1 | [ICP, pain and plays](playbook/01-icp-pain-plays.md) | How to turn "who buys and why" into segments and plays |
| 2 | [Signal design](playbook/02-signal-design.md) | Picking signals that mean pain or intent, with a catalogue |
| 3 | [Floor, filters, scoring](playbook/03-floor-filters-scoring.md) | The scoring model, caps, tiers and how to calibrate them |
| 4 | [Sourcing and screening](playbook/04-sourcing-screening.md) | Building the account list and paying for as little data as possible |
| 5 | [Personas and contacts](playbook/05-personas-contacts.md) | Title dictionaries, who to contact at which kind of account |
| 6 | [Messaging](playbook/06-messaging.md) | Email, LinkedIn and call openers, plus the AI drafting and checking chain |
| 7 | [Channels and sending](playbook/07-channels-sending.md) | Email infrastructure, LinkedIn campaigns, the calling queue |
| 8 | [Always-on operations](playbook/08-always-on-ops.md) | The daily loop, guards, reply handling, Slack alerts |
| 9 | [Spend control](playbook/09-spend-control.md) | Cost per account, gates, weekly budgets |
| 10 | [Measurement](playbook/10-measurement.md) | What to track and how the score evolves |
| 11 | [Lessons learned](playbook/11-lessons-learned.md) | Things that broke in production and the fix for each |
| 12 | [Rollout plan](playbook/12-rollout-plan.md) | Week by week, from blank page to always-on |
| 13 | [Architecture and stack](playbook/13-architecture-stack.md) | How the tables connect, the tools we used and alternatives, the research agent, warm routing, who does what |
| 14 | [Signal tracking](playbook/14-signal-tracking.md) | Where each signal is stored, update rules, expiry, product usage, static tiers that signals raise, alerts, pull vs push, keeping sources honest |
| | [Glossary](playbook/glossary.md) | Every term used here, in one line each |

### Part 2: the full engine

Chapters 0 to 14 build the scoring and sending machine. Part 2 covers everything around it: every lead source, the people who work the leads, agencies, and how it is measured.

| # | File | What you get |
|---|---|---|
| 15 | [The whole engine](playbook/15-the-engine.md) | Every lead source and channel on one page, what the build taught us, where to start |
| 16 | [Leads, stages and stacking](playbook/16-leads-and-funnel.md) | The lead object, stages, lead source vs deal source, signal stacking |
| 17 | [Routing, SLAs and the chase](playbook/17-routing-slas.md) | Who owns which lead, the 2, 3 and 6 day chase ladder, the daily check |
| 18 | [How to work each lead source](playbook/18-working-each-source.md) | What each source means, how to open, what to ask for |
| 19 | [Calls that book meetings](playbook/19-calls-that-book.md) | Anatomy of a booked call, six patterns, objections, the review loop |
| 20 | [The SDR team](playbook/20-sdr-team.md) | Queues, sequences, rhythm, metrics, credit, onboarding, hiring |
| 21 | [Agencies](playbook/21-agencies.md) | Two-way data, attribution rules, the scorecard, when to cut |
| 22 | [Other plays](playbook/22-other-plays.md) | Exec outreach, event interest lists, gifting, competitive proof |
| 23 | [Attribution and reporting](playbook/23-attribution-reporting.md) | Definitions, the SQL target, the weekly report, verification |
| 24 | [AI operator](playbook/24-ai-operator.md) | Running the checks and reports with an AI assistant, safely |
| 25 | [Economics and capacity](playbook/25-economics-capacity.md) | Working backwards from a revenue goal. Not in the original build |
| 26 | [Governance](playbook/26-governance.md) | What is portable, consent, access, the pre-publish checklist |

To document your own live system in this format, use [`prompts/build-playbook-from-a-live-system.md`](prompts/build-playbook-from-a-live-system.md).

## Messaging frameworks

[`frameworks/messaging-frameworks.md`](frameworks/messaging-frameworks.md) has fill-in frameworks for every touch: the four-paragraph first email (fact, pain and outcome, proof, ask), persona branches, four ask styles, follow-ups, the LinkedIn peer-insight sequence, call openers, warm-signal messages, reply handling, and a pre-send checklist. Each one has worked examples from both example companies.

## Start here for your company

1. Copy [`templates/company-profile.md`](templates/company-profile.md) and fill it in. Budget half a day with someone who has been on sales calls, plus time to measure team sizes at 10 to 20 customers.
2. Copy [`templates/signals.json`](templates/signals.json), [`templates/scoring.json`](templates/scoring.json) and [`templates/personas.json`](templates/personas.json). Delete the signals that don't apply, add your own.
3. Score 30 accounts by hand in a spreadsheet, then with the tool:
   ```
   python3 tools/score.py --config templates/scoring.json --signals templates/signals.json --accounts your-accounts.csv
   ```
4. Follow the [rollout plan](playbook/12-rollout-plan.md).

Two filled-in examples show how the same method produces different systems:

- [`examples/sales-enablement-saas/`](examples/sales-enablement-saas/): the original build, anonymised. Hiring-led signals.
- [`examples/security-compliance-saas/`](examples/security-compliance-saas/): a made-up second company, to show what changes when the pain is different. Event and regulation-led signals.

## Tools

| Tool | What it does |
|---|---|
| [`tools/score.py`](tools/score.py) | Applies floor, filters, points, caps and tiers from your config to a CSV of accounts. Writes score, tier, flags, signals fired, a copy-safe opening line, caller context and the score version. Stops with a list if the config reads a column your CSV lacks |
| [`tools/check_copy.py`](tools/check_copy.py) | Checks email drafts against hard rules (length, banned phrases, a dated fact, "open role" phrasing, one question, subject rules) before anything is sent |

Both use only the Python standard library (3.9+). Field reference: [`templates/README.md`](templates/README.md). The sending, reply-watching and alert scripts described in chapters 7 and 8 aren't included; those chapters are their spec. `python3 tools/test_tools.py` checks both against the examples; run it after changing a tool or config.

## Using it with an AI assistant

Point Claude, ChatGPT or Cursor at this repo and ask it to set up the system for your company. [`AGENTS.md`](AGENTS.md) tells it how: interview you with the company profile, write your configs, score a test list, draft messaging, and stop for your approval at each gate. In Claude Code, `CLAUDE.md` loads it automatically.

## What's deliberately not here

- Vendor-specific build files (Clay table JSON, API bodies). Each chapter names what we used and why, so you can swap in your own.
- Any customer, prospect or contact data.
- Copy to paste. The messaging chapter gives structures and rules. Copy written for another company's pain reads like it.
