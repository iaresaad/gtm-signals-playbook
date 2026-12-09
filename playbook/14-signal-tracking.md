# 14. Signal tracking

Chapter 2 decides which signals matter. This chapter is about keeping them true over time: where each one is stored, how it's refreshed, when it expires, what happens the moment it fires, and how you find out a source has gone quiet.

It draws on two builds:

- **Build A** (the sales-enablement example): cold-heavy. Weekly job and company pulls, a scored account list in files, no CRM writes.
- **Build B**, a sales-tool company with a free product tier: warm-heavy. Social engagement, review-site follows, website visits and product usage, scored in the enrichment tool and pushed to the CRM daily, with alerts on key triggers and an outbound agency working the lists.

Most companies need parts of both.

## The tracking loop

Every signal goes through the same six steps. Write each one down per signal, in the signal register ([`templates/signal-register.csv`](../templates/signal-register.csv)).

| Step | Question | Example |
|---|---|---|
| Capture | Which source detects it, and is it pulled on a schedule or pushed to you? | Weekly job-posting search (pull); website visitor tool webhook (push) |
| Store | Does it belong to a person or an account, and which field holds it? | A post reaction belongs to the person; a funding round to the account |
| Update | What happens when new data arrives: overwrite, keep the first, add to a list, recount? | See the update rules below |
| Expire | How long is it valid after its date? | Job post 90 days; funding 180 days |
| Act | What happens when it fires: re-score only, alert someone, raise the tier, start a sequence? | A competitor's customer signing with you alerts the account owner the same day |
| Monitor | How do you know the source still works? | Weekly count per source; zero for a week is an alert |

## Where a signal lives

**Behaviour belongs to people. Facts about the company belong to the account.**

- **Person level:** anything a person did. They reacted to a post, followed you on a review site, visited a page (when the visitor tool identifies the person), signed up for the product. Store the raw signal on the person.
- **Account level:** facts about the company. Hiring, funding, launches, acquisitions, leadership changes, the tools they use.
- **Account rollups:** counts derived from the people beneath the account ("3 people here follow us on the review site"). Computed, never typed in or written directly. If you write rollups by hand, they drift from the people they summarise.
- **Your own actions:** what you or your agency did (emailed them, which campaign reached them). Keep these in separate fields from what the prospect did. Mixing "we emailed them" with "they engaged with us" makes intent reports meaningless.

A rule that saves pain later: **never put a name in a field name.** `engaged_with_competitor_x` breaks the day a competitor is renamed or a new one appears. Use one field (`competitor_engaged`) with a list of options, and keep the list of tracked competitors, employees and influencers in one config the tracking reads.

## Update rules

Every field gets exactly one. Write it next to the field.

| Rule | Behaviour | Use for |
|---|---|---|
| Overwrite | Replace with the latest value | Last engagement date, current hiring trend, persona |
| Set once | Write only if empty; never change | First sign-up date, first follow date, date your agency first contacted them |
| Append | Add to a list; never remove | Which competitors they engaged with, which campaigns reached them, which key pages they visited |
| Rolling count | Recount from source each run over a fixed window | Engagements in the last 90 days, logins in the last 30 |
| Best seen | Keep the highest-quality value, not the latest | Engagement type: a comment beats a share, which beats a link click, which beats a reaction |
| Rollup | Computed from the people beneath the account | People at the account following you; people at the account using the product |

Two traps:

- **Append fields need a date beside them.** A list that only grows says "this person once engaged with competitor X" forever. Keep `competitor_engaged_last_date` (overwrite) next to it, and let the signal fire only inside its window.
- **Set-once fields can't expire on their own.** "Signed up for the product" is set once, but the signal is "signed up recently" or "active recently". Score the dated or rolling field, not the checkbox.

## Engagement quality

Not all engagement means the same thing. Rank the types and keep the best one seen:

1. Comment (they wrote something, so the topic matters to them)
2. Share or repost
3. Link click
4. Reaction

Also record **whose content** they engaged with, as separate signals:

| Whose content | What it tells you |
|---|---|
| Your company page | Aware of you |
| Your employees' posts | Aware of a person they could reply to; route outreach from that person |
| Competitors' content | In the market. The specific competitor tells you the comparison to prepare for |
| Independent voices in your category | Which voice they trust; a useful reference in messaging |

## Product usage signals

If you have a free tier or a trial, product usage beats anything you can see from outside. Track at the account level (rolled up from users):

| Signal | Why |
|---|---|
| Sign-up exists (with date) | Someone has the problem enough to try |
| Active users in the last 30 days (rolling) | It stuck past the first session |
| Hit the paywall or a plan limit | Ready for the conversation about paying |
| Invited colleagues (rolling count) | It's spreading; a team problem, not one person's |
| Power users (a defined usage bar) | A champion exists |

A casual sign-up and a conversion-ready account look the same in a sign-up count. Set a bar from your own conversion data (Build B used three or more logins, a paywall hit, or a colleague invite) and score accounts that clear it.

**The sales-assist motion.** Engaged users are usually not the buyer. Reach out to them to understand the pain and get an introduction to the budget holder, and track it: call completed (date), introduction to the buyer received, outcome (introduction given, not ready, no response, disqualified). Without these fields you can't measure how often user conversations turn into buyer meetings.

## Static tier and elevation

Many teams already have account tiers (Tier 1, 2, 3) from fit and strategic value. Signals shouldn't replace them; they should raise accounts above their tier when something happens.

- The static tier is the floor. **Signals only move an account up.**
- Record why it moved (`elevation_reason`: the signals behind it). That's what the rep leads with.

| Static tier | Signal score | Effective tier | Action |
|---|---|---|---|
| 1 | any | 1 | Work now |
| 2 | 40+ | Raised to 1 | Alert the owner |
| 2 | 20 to 39 | 2 | Queue for this week |
| 3 | 40+ | Raised to 2 | Into the active pool |
| 3 | under 20 | 3 | Monitor, don't contact yet |

`tools/score.py` does this when `scoring.json` has an `elevation` list and the accounts CSV has a `static_tier` column (see [`templates/README.md`](../templates/README.md)).

## Acting on a signal

Most signals only change the score, and the weekly or daily run picks the account up. A few are worth an interruption. Decide which in advance; if everything alerts, nothing does.

| Trigger | Alert | Action |
|---|---|---|
| A competitor's customer signs with you | Same day, to the owner of every account that uses that competitor | Outreach the same day. "We just started working with <customer>" (with their permission) |
| An account's effective tier jumps | A task for the owner with the elevation reason on it | This week |
| A reply on any channel | Slack, tagging the inbox owner ([08](08-always-on-ops.md)) | Within the hour |
| Account hits the product paywall | Task for whoever runs sales assist | Within a day |

Some deadline signals (a company preparing to go public, a compliance audit date) can be allowed to skip the score threshold, but write the rule down and keep it rare.

## Pull or push

| | Pull (on a schedule) | Push (the source tells you) |
|---|---|---|
| Good for | Hiring, funding, launches, headcount, review-site follows | Website visits, product events, replies, deal stage changes |
| Cost | Predictable: you control how often | Can spike with traffic |
| Risk | Late by up to one interval | Silent failure if the webhook breaks |

Build A replaced a continuously running job watcher with a weekly pull using a 7-day window: about 2 credits a week against 37, and a week's delay didn't matter for job posts. Pull anything where a few days don't matter; push only what needs same-day action.

## Where the score is computed

Compute the score in one place, from the stored signals, and push the result to wherever reps work. Never let anyone edit the score by hand, and don't compute it separately inside the CRM. One calculation keeps it auditable: you can always answer "why is this account 85?"

Build A computed in the table and files and never wrote to the CRM. Build B computed in the enrichment tool and pushed score, tier, effective tier and elevation reason to the CRM on a daily sync.

## Handing lists to an agency or SDR team

Give them lists already cut and explained, so they never interpret raw signals:

| List | Criteria | Lead angle |
|---|---|---|
| Priority 1 | Effective tier 1 and a high score | The elevation reason, with the signals stacked |
| Priority 2 | Tier 1 or 2 with a medium score | The single strongest copy-safe signal |
| Warm, unworked | Followed or engaged with you, and no outreach logged yet | Category interest, without saying how you know |
| Monitor | Tier 3 with any signal | Don't contact; wait for more |

The "unworked" list only works if the agency's actions are logged in their own fields (see above).

## Keeping sources honest

Signals fail silently. A broken source looks exactly like a quiet market.

- **Count fires per source per week.** A source that drops to zero, or halves with no reason, gets checked before anyone concludes the market went quiet.
- **Test a new source on 10 accounts you know** before paying for it: does it return data for them, and is the data right?
- **Log every run** with how many records came in, and alert when a run errors. Build A's reply watcher crashed for six days on a deleted campaign, and two replies went unnoticed ([08](08-always-on-ops.md)).
- **Re-check identity.** Engagement tools match people to companies by name; check the payload carries a domain, or you'll merge two companies with similar names.

## Points for things that don't change

Build B gave points to "multi-product company" (set once) and "competitor in their stack". Under this playbook's rules ([00](00-principles.md)) those are company shape: they decide the play and the pitch, so they belong in filters. If you want them to affect ranking, give them a date and a window (a second product launched this year, a competitor contract renewing this quarter) so they behave like signals.

## Your tracking plan

Copy [`templates/signal-register.csv`](../templates/signal-register.csv) and fill in one row per signal, live and parked. Review it with the weekly checks: any row with no fires for a month is either a broken source or a signal to cut.
