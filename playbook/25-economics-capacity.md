# 25. Economics and capacity

**Not in the original build.** We ran the engine against an SQL target. We did not build a full cost and capacity model. A senior GTM leader will ask for one, so here is the method. Every number in this chapter is illustrative.

## Work backwards from the revenue goal

```
New revenue goal
  ÷ average deal size            = deals to win
  ÷ win rate from SQL            = SQLs needed
  ÷ held-meeting to SQL rate     = held meetings needed
  ÷ show rate                    = meetings to book
  ÷ lead-to-meeting rate, by source = leads needed, by source
```

Run the last line per source. Sources convert so differently that one blended rate is useless ([15](15-the-engine.md)).

Illustrative: 20 deals a quarter at a 25% win rate from SQL needs 80 SQLs. At 70% held-to-SQL and 80% show rate, that is about 143 meetings booked.

## Capacity

| Question | How to answer it |
|---|---|
| How many warm leads can one SDR work properly a week? | Measure touches per lead to reach a conversation, then divide a week's dials |
| How many meetings can one AE hold and still run deals? | Ask the AEs, then check their calendars |
| What is the ceiling of each source? | Product sign-ups and inbound are capped by traffic. Cold is capped by list quality and sender limits |

When warm leads exceed SDR capacity, leads age and the chase ladder fills ([17](17-routing-slas.md)). That is the signal to hire, not a quarterly plan.

## Cost per SQL, by channel

| Channel | Cost to include |
|---|---|
| SDR | Salary, commission, tools, manager time |
| Agency | Retainer and per-meeting fees |
| Automated outbound | Data credits, mailboxes, sending tools ([9](09-spend-control.md)) |
| Exec outreach | Tool seat and the exec's time |
| Events and gifting | Programme cost |

Compare cost per SQL and, when you have enough closed deals, cost per won deal and payback period. A channel with cheap meetings and no wins is expensive.

## What else belongs in the model

- **Show rate and no-show recovery.** A booked meeting that is not held is not pipeline.
- **Handoff quality.** What the AE receives before the first meeting, and whether they read it.
- **Time to first touch**, by source.
- **Lifecycle after the sale.** Expansion and referral leads use the same lead object and the same rules.
- **Marketing as a source of signals.** Content and paid create the engagement your engine works. Plan them together.

## Fill in

[`templates/capacity-model.csv`](../templates/capacity-model.csv).
