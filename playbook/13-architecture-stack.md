# 13. Architecture and tool stack

How the pieces connect, which tools did which job, and what to swap in if you use different ones. The original build ran on Clay, but the layout works in any tool that has tables, lookups and per-row API calls.

## The tables

```
 SOURCES (push rows in)               BASE                     PEOPLE                    CHANNELS
 Discovery search ──┐
 Job postings ──────┼─► Accounts ─────────────────► Contacts ──────────► push scripts ─► Email tool
 Engagement events ─┤   (one row per domain)        (one row per          (guards)       LinkedIn tool
 Website visitors ──┘        ▲  ▲  ▲                 account × role)                       Call queue
                             │  │  │                     ▲
 REFERENCE (read by lookup)  │  │  │                     │
 Exclusions ─────────────────┘  │  │     Sent / do-not-contact
 Prior industry reviews ────────┘  │
 Human review list ────────────────┘
```

| Table | One row per | Holds |
|---|---|---|
| Source tables | Candidate or event | Raw input from one source. Events from webhooks land here, never straight in Accounts |
| Accounts | Company (domain) | Exclusion result, industry approval, counts, floor result, filters, signals, score, tier, opening line |
| Contacts | Account × persona role | Person, LinkedIn URL, email, persona branch, draft, rule-check problems, review verdict, Send Ready |
| Warm contacts | Engager | Same columns as Contacts, filled from the engagement source instead of a people search |
| Reference tables | Domain or person | Customers and open deals, competitors, past industry decisions, human review lists, already-contacted people |

**Rules that kept it maintainable:**

- **Sources push, Accounts reads.** New companies are pushed into Accounts with identity fields only (domain, name, source), so they face the same exclusion, approval and floor steps as everything else. Signals from event tables reach Accounts by lookup on domain.
- **One writer per field** ([principle 5](00-principles.md)).
- **Never map a webhook onto a key column.** In Clay, mapping a webhook onto the Accounts domain column rewrote the domain on every existing row.
- **Every paid column has a run condition**, and auto-run keeps existing results.
- **Formulas live in version control.** We generated the Clay score formula from the Python scorer's config and checked both gave the same score on every account before pasting it in.
- **Test on 5 rows with auto-run off** before turning a table on.

## The stack we used, and alternatives

| Job | We used | Alternatives | What to check before choosing |
|---|---|---|---|
| Tables, enrichment, gates, AI columns | Clay | A database plus scripts; Airtable plus scripts | Credit vs action pricing; run conditions; webhook limits |
| People and company data, counts by title, job postings | Crustdata | Apollo, People Data Labs, Coresignal | Can it count people by title at a company? Cost per count? Job posting coverage? |
| Company discovery, people search, research evidence | Exa | Google search APIs, Perplexity, Firecrawl for page reads | Cost per query; does it return headcount and funding for free? |
| LinkedIn engagement (warm) | Jungler | Trigify, Teamfluence, Vector | Does the payload include a company domain, not just a name? |
| Website visitors (warm) | Warmly | RB2B, Clearbit Reveal, Koala | Person-level vs company-level; country coverage |
| Email finding | Moltsets, then a Clay waterfall | Findymail, Prospeo, LeadMagic | Hit rate on your ICP; cost per found email |
| Email sending | Instantly | Smartlead, Lemlist, Outreach | API for adding leads with custom variables; stop on reply; workspace dedupe |
| LinkedIn sending | HeyReach | Expandi, Dripify, La Growth Machine | API to add leads to a running campaign; multiple senders; inbox API for replies |
| Phone numbers | (not bought yet) | A phone waterfall in Clay; Lusha, Cognism | Mobile coverage on a real list (see below) |
| Alerts | Slack incoming webhook | Teams, email | Tagging people, including external members |
| CRM | HubSpot (read-only for exclusions) | Any | Write a plain score property from outside; don't build the score inside the CRM |
| Scheduler | launchd on a laptop | cron on a server, GitHub Actions, a cloud scheduler | Does it run while the laptop sleeps? |

**Test coverage before buying.** For any data source, take 10 accounts you know well and check: does it return data for them, and is it right? A tech-stack source that covers 3 of 10 can't carry 25 points.

**Mobile coverage.** If you plan to call, test the phone waterfall on a real list in week one. Under about 50% mobile coverage, the calling motion stalls no matter how good the signals are.

## The research agent

Launches, acquisitions and incumbent tools came from a two-step research process that kept the AI honest:

1. A script runs a few searches per account (launches since a date, acquisitions in the last 180 days, mentions of competitor tools) and saves the raw results to an evidence file.
2. An AI reads **only** that file and writes findings as JSON. Every finding must carry a source URL that appears in the evidence, and a date from the source.
3. A validator drops any finding whose URL isn't in the evidence or whose date is missing.

Template: [`templates/research-prompt.md`](../templates/research-prompt.md).

## Ranking warm engagers

People who engage with posts arrive by the thousand. Most are the wrong function. The routing step:

1. Drops customers, open deals, competitors and anyone already contacted.
2. Drops titles that don't match a persona.
3. Ranks the rest. Engagers at companies already queued from cold signals rank first. Our formula: tier points (Priority 40, Hot 30, Warm 20, Cold 10) + engagement (comment 5, reaction 2, capped at 20) + recency (10 if this week, 5 if this month).
4. Sends at most two people per company into Warm contacts.
5. New companies (not yet in Accounts) go into Accounts as candidates, capped per day, and wait for industry approval like everything else.

## Who does what

| Role | Owns |
|---|---|
| Builder | Tables, data wiring, scoring model, scripts, runbook |
| GTM lead | ICP, plays, messaging, approvals of fit and copy |
| Senders (founders, AEs) | Their own replies; approve copy sent in their name |
| Caller | Calls, dispositions, objections, script notes |
| Whoever controls the website | Visitor tracking pixels |

Write the names in your company profile. Replies need an owner per inbox, and that owner is who the Slack alert tags.
