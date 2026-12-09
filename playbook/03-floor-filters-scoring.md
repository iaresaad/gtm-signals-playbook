# 3. Floor, filters and scoring

The scoring model turns signals into a ranked queue. It lives in two config files ([`templates/scoring.json`](../templates/scoring.json) and [`templates/signals.json`](../templates/signals.json)) and one scorer ([`tools/score.py`](../tools/score.py)), so a weight change is a one-line edit.

## The run, in order

1. Exclusions (customers, open deals, competitors, do-not-contact). Excluded rows stop here.
2. Industry fit (AI proposes, person approves). Unapproved rows stop here.
3. Floor checks, cheapest first. A failed check stops the row and records which check failed.
4. Filters: segment, team structure, hiring pace, play.
5. Signals: sum the points of everything that fired.
6. Caps.
7. Tier.
8. Strongest signal becomes the opening line.

## Filters (no points)

| Filter | Example rule |
|---|---|
| Ratio | sellers ÷ buyer-function headcount |
| Team structure | 1 to 3 = solo, 4 to 9 = lean, 10+ = established (the first example calls them army of one, lean team, segmented) |
| Hiring pace | open roles in the served team ÷ its size: under 10% flat, 10 to 25% moderate, over 25% aggressive |
| Segment | by served-team size: 20 to 150 small, 150 to 1,000 mid, 1,000+ enterprise |
| Play | solo → Play 2, otherwise Play 1 |

These thresholds start provisional. Revise them after you see the distribution across 100+ accounts.

## Points

Points reflect how strongly a signal predicts a good conversation. Start from judgement, then correct with data.

The scale we started with:

| Strength | Points | Example |
|---|---|---|
| Direct, recent, about the buyer function | 25 to 30 | First hire or exec hire in the buyer function, open role there |
| Strong pain multiplier | 15 to 20 | Acquisition as acquirer, aggressive hiring, key page visit |
| Supporting | 8 to 15 | Funding, launch pace, stretched ratio (caller context only), new sales leader |
| Weak or context | 5 to 10 | Unusual title, multi-product company |

A person's review can be a signal too. When a sales lead hand-reviewed a list and marked accounts "work first", that scored 30 and put the account in a Priority tier above Hot. Human review points sit outside the caps, because they're a separate judgement, not a repeat of the same fact.

## Caps

One underlying fact often fires several signals. Caps stop it counting several times.

| Cap | Limit | Why |
|---|---|---|
| Hiring | 35 | Open role + unusual title + aggressive hiring reached 55 from one job post |
| Website | 25 | Key page + any page + multiple visitors is one company's browsing |
| Social | 25 | One person reacting to three posts is one person |
| Ratio + hiring combined | 40 | Both measure the same pressure from two angles |

Put every signal in a `cap_group` in the config. The scorer sums each group, applies its cap, then applies any combined caps.

## Tiers

| Tier | Our threshold | Action |
|---|---|---|
| Priority | Human "work first" | Before everything else |
| Hot | 60+ | Call this week; email and LinkedIn first, call within 48 hours |
| Warm | 30 to 59 | Next calling block |
| Cold | 1 to 29 | Email and LinkedIn only |
| Monitor | 0 | In the universe, nothing has fired yet |

**The distribution check.** Score the whole list, then look at the shape. If more than a quarter is Hot, the bar is too low and Hot stops meaning anything. With 30 accounts you want 5 to 7 Hot: a week of calling, not a backlog.

## What to watch after the first run

1. **Everything scores the same.** If 25 of 30 accounts land between 30 and 45, widen the weights.
2. **One source does all the work.** If every account is a website visitor, the ranking is just recency. Compare the top 10 by score with the top 10 by visit date. If they match, the cold signals aren't contributing.
3. **The floor removes too much.** If fewer than 20 accounts survive, you need a sourced list as well as inbound.

## Output fields

| Field | Contents |
|---|---|
| `score` | Integer after caps |
| `tier` | Priority, Hot, Warm, Cold, Monitor; or Excluded / Below floor, which aren't scored |
| `floor_fail` | Why it failed the floor, "missing data: field", or "overridden: ..." |
| `flags` | Context that changes the approach but not the score, e.g. "being acquired: likely buying freeze" |
| `signals_fired` | Names of signals that scored |
| `opening_line` | The strongest signal that is dated and safe to say to the prospect, as a sentence. Empty means nothing is safe to open with yet |
| `caller_context` | Every fired signal as a sentence, including ones never said in copy (website visits, ratios, internal reviews) |
| `play` | Which play |
| `score_version` | e.g. `v1-2026-11`. Bump it on every weight change |

Some signals score but must never reach the prospect: website visits, an internal "work first" call, a stretched ratio (it states their team size back), a security incident. Mark them `copy_safe: false` in `signals.json`. They still rank the account and brief the caller.

A note on shape versus pain: the ratio of sellers to enablers is company shape, so it's also a filter. We still gave a very stretched ratio a few points as a proxy for felt pain, kept it under a combined cap with hiring pace, and never let it into copy. If you can't argue why a shape measure signals pain right now, leave it as a filter.

## Changing the model

1. Edit points in `scoring.json` / `signals.json`.
2. Bump `score_version`.
3. Re-run the scorer over the last scored list.
4. Look at what moved between tiers, and check each move makes sense to someone who knows the accounts.
5. If you run scoring in Clay or a spreadsheet as well, regenerate that formula from the same config and check the two scorers agree on every account. Ours had to match the Python scorer on 101 of 101 accounts before it went live.
