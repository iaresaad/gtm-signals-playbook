# 2. Signal design

A signal earns points only if it means one of two things:

1. **Pain:** the company has the problem your product solves, or it's getting worse.
2. **Intent:** someone there is looking at your category, your competitors or you.

Everything else is a filter or nothing.

## Warm and cold

| | Warm signals | Cold signals |
|---|---|---|
| What it means | A person is engaging with the category or with you | The company shows the problem, maybe without knowing a category exists |
| Lives on | The person (keep the raw behaviour on the contact) | The company |
| Examples | Website visit, LinkedIn reaction to a competitor's post, webinar sign-up, free trial | Job posting, new exec, acquisition, product launch, funding round |
| Typical sources | Website de-anonymisation, LinkedIn engagement tracking, your forms and product data | People-data APIs, job feeds, news and web search |
| Lead with | "You've been looking at this problem" without saying how you know | The dated fact itself |

Keep raw warm behaviour on the person and roll it up to the company. If you only store "3 people from Acme visited", you can't contact the one who looked at pricing.

## Signal catalogue

Start from this list, keep what fits your pain, and add your own. Each row is one entry in [`templates/signals.json`](../templates/signals.json).

### Hiring and people moves

| Signal | Means | Window |
|---|---|---|
| First hire in the buyer function | Budget just appeared; new hires tend to set up their tools early | 90 days |
| New exec in the buyer function | New leaders often review tools in their first months | 90 days |
| Open role in the buyer function | The team is growing or someone left; either way there's work piling up | While posted, max 120 days |
| Unusual title in open roles (e.g. "AI Enablement Lead") | They're redesigning the function | While posted |
| Aggressive hiring in the team you serve | Your product's load grows with headcount | Last 90 days |
| New senior leader in the team you serve | New leaders bring new tools and want quick wins | 90 days |
| Champion moved to a new company | A past user or buyer in a new seat. They already know the product | 120 days |

### Company events

| Signal | Means | Window |
|---|---|---|
| Acquisition (as the acquirer) | Two teams to merge, retrain and consolidate tools | 180 days |
| Being acquired | Buying freeze. Score zero, flag it as context | |
| Product launch pace increasing | More to learn, sell, support or secure | Compare last 6 months to the 6 before |
| Funding round | Budget plus a hiring plan | 12 months |
| New market, region or office | New team to build, new rules to follow | 180 days |
| Regulation or audit deadline | A dated obligation | Until the deadline |
| Outage, breach or public incident | Pain is now visible to leadership | 90 days |

### Competitive and stack

| Signal | Means |
|---|---|
| A competitor's customer became your customer | Their peers will ask why |
| Uses a tool you replace | Replacement pitch, needs renewal timing to be strong |
| Renewal window open on that tool | The best competitive signal if you can get the data |
| Uses a tool you integrate with | Easier deployment, good for proof |

### Intent

| Signal | Means |
|---|---|
| Key page visit (pricing, demo, integrations) | Evaluating. Contact within 24 hours |
| Any website visit, identified | Awareness |
| Several people from one company visiting | A buying group forming |
| Engaged with a competitor's LinkedIn post | Researching the category |
| Engaged with your team's LinkedIn post | Knows you |
| Engaged with an industry voice's post on the topic | Interested in the problem |
| Review-site research on your category | Shopping, if you can afford the data |
| Free trial or sign-up | Your best warm lead |

## Rules for a good signal

1. **It must have a date.** Undated signals can't make a "why now" line and can't expire.
2. **It must expire.** Give each signal a window. We held any draft whose signal was more than 120 days old, because "you posted this role in June" in December reads as lazy.
3. **It must be checkable.** Store the source URL with every finding. An AI research step that can't cite a source for a claim drops the claim.
4. **Direction matters.** "Acquisition" scored 20 when the company was the acquirer and 0 when it was the target.
5. **Define what doesn't count, in writing.** For product launches: partnerships aren't launches, marketplace listings of an existing product aren't launches, features announced the same day are one launch, consumer products don't count for a B2B pain.
6. **Gate signals on fit.** Launch pace only scored for software companies. A jewellery brand's seasonal collection doesn't create the same training load.
7. **Watch for one fact firing three signals.** "First enabler hired", "enablement role open" and "unusual enablement title" can all come from one job post. Caps handle it (see [03](03-floor-filters-scoring.md)).

## Status for each signal

Mark every signal with one of:

- **live:** data flows, it scores
- **parked:** designed, waiting on a tool or budget. Scores 0
- **inactive:** field exists so the schema doesn't need reopening, scores 0, clearly labelled so nobody reads an empty column as "nothing happened"

How each signal is stored, refreshed and monitored once it's live is in [chapter 14](14-signal-tracking.md).

## How we picked ours

We wrote the full list (about 30 signals) in week one, then cut it to what could fire with the tools we had. Twelve went live, plus two levels of human review. The rest stayed parked until a tool justified its cost: social listening was parked until the company ran ads, then a cheaper LinkedIn engagement tool made it worth turning on.

Start with five to eight live signals. You can't tell which ones matter until you've seen replies against them (see [10-measurement](10-measurement.md)).
