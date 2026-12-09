# 4. Sourcing and screening

Sourcing finds candidate companies. Screening decides which ones pass the floor. The two are separate steps with separate costs, and most of the money goes on screening, so the goal is to send fewer, better candidates into it.

## Where candidates come from

| Source | How | Good for | What we learned |
|---|---|---|---|
| Semantic company search (we used Exa) | Natural-language queries like "B2B payroll software company with a sales team in Europe" | Breadth, cheap (about $0.10 per 100 results) | Only about 6 results per query landed in our size band. 250 queued accounts a week needed about 120 queries, not the 30 we planned |
| People-data company search (we used Crustdata) | Structured filters: industry, headcount, location | Precise filters | Cost about 2.9 credits per queued account against 1.4 for the search-first route. We retired it |
| Job posting search | Weekly pull of postings matching your buyer-function titles | Accounts with a live signal already attached | A weekly pull cost about 2 credits against about 37 for a continuous watcher with the same filters |
| LinkedIn engagement (we used Jungler) | People who react to or comment on posts by competitors, industry voices and your team | Warm accounts and warm people at once | Of about 5,000 engagers, most were the wrong function. The persona filter did most of the work |
| Website visitors (Warmly, RB2B and similar) | De-anonymised visits | Strongest warm signal | Person-level identification is US-weighted |
| Hand-reviewed lists | Someone on the sales team marks a list "work first / worth a look / skip" | Encoding judgement you can't buy | Store it as data and score it (see [03](03-floor-filters-scoring.md)) |
| Lookalikes of best customers | Seed with 10 to 20 customers | Calibrating the floor and the signals | Use the customers to set thresholds before using them to find more |

Every row that enters carries `source` and `source_detail`, so you can later see which source produced meetings.

## Free pre-filters before any paid call

Discovery APIs often return free fields. Use them to drop rows before screening:

- Headcount outside the band (we dropped under 300 and over 20,000)
- HQ country outside your markets
- Already screened (keep a file of every domain ever screened, with the date)
- On the exclusion list
- A competitor or adjacent vendor
- Clearly the wrong industry from the description

## Screening: count the people that matter

The floor usually needs counts: how many people in the buyer function, how many in the team you serve. Get them from a people-data API with title filters built from your title dictionary ([05](05-personas-contacts.md)).

**Fail fast.** Run the cheapest count first and stop as soon as one check fails:

1. Buyer function count (0.2 credits). Zero means stop.
2. Served team count (0.5 credits). Outside the band means stop.
3. Company profile, only if still passing.

Record which check failed, so "why isn't X in the list?" has an answer.

**Use counts you already have.** If a source already supplied headcount or team counts, skip the paid lookup. In Clay we had `Count (import)` columns, and the paid search ran only when they were empty.

## Industry approval

A new company with no prior review gets an AI proposal (fit yes or no, plus a one-line reason), then waits for a person. Approving in batches works: the AI-yes list goes to a person, they skim and approve, the AI-no list stays pending for a second look. In one batch of 190 companies, 137 were AI-yes and approved; the 55 AI-no were services firms, insurance, staffing and five competitors.

Store every decision with its reason and date in a review file. The next run reads it and doesn't ask again.

## Dedupe

- Accounts: on normalised domain (lowercase, strip `www.`, strip subdomains, resolve link shorteners). Keep the oldest row.
- People: on LinkedIn profile URL (normalise `de.linkedin.com` and trailing `/en`), then on email.
- Events: on person + item + action (a webhook can deliver the same event twice).

## Weekly volume

Spend is capped by how many candidate rows each run adds, not by how often it runs. Decide a weekly target (ours was 200 to 300 new queued accounts), then work back:

```
queued per week ÷ pass rate = candidates to screen
(candidates × cost to screen) + (queued × cost to enrich a queued account) = weekly cost
```

In our build, screening cost about 0.25 credits per candidate and each queued account cost about 1 more (profile, jobs, research). With a 60% pass rate, 250 queued accounts needs about 420 screened: 420 × 0.25 + 250 × 1 ≈ 355 credits a week. Check that against your balance before turning anything on.
