# Templates: field reference

What every field in the config files and the accounts CSV means. Copy the templates into a folder named after your company and edit the copies.

| File | What it is |
|---|---|
| `company-profile.md` | The worksheet. Fill it in first |
| `scoring.json` | Exclusions, floor, derived fields, filters, plays, caps, tiers, flags, optional elevation |
| `signal-register.csv` | One row per signal: source, pull or push, frequency, field, update rule, window, what happens when it fires, health check ([chapter 14](../playbook/14-signal-tracking.md)) |
| `signals.json` | Every signal: points, conditions, date and expiry, opening-line sentence |
| `personas.json` | Title dictionary and who to contact at which segment (a spec for your people searches; no tool reads it yet) |
| `accounts-template.csv` | Column headers for the accounts the scorer reads |
| `copy-rules.json` | Hard rules for `tools/check_copy.py` |
| `email-prompt.md` | The AI drafting prompt, brief format and LinkedIn DM template |
| `research-prompt.md` | The evidence-only research agent |
| `runbook.md`, `decision-log.md`, `exclusions.csv` | Operations |

## Conditions

Used in `exclusions`, `floor`, `floor_overrides`, `flags`, `plays[].when`, and signals' `when` and `requires`:

```json
{"field": "seller_count", "op": ">=", "value": 20, "label": "under 20 sellers"}
```

| op | True when | `value` |
|---|---|---|
| `truthy` | The cell is yes, true, 1, y or x (any case) | none |
| `falsy` | Not truthy (including empty) | none |
| `present` | The cell isn't empty | none |
| `>=` `>` `<=` `<` | Numeric comparison. An empty or non-numeric cell is always false | a number |
| `==` `!=` | Numeric if `value` is a number, otherwise case-insensitive text | number or text |
| `in` `not_in` | Text is (not) one of a list | a list |

`label` is what the output shows when the condition decides something (why an account was excluded or failed the floor).

## scoring.json

| Key | Meaning |
|---|---|
| `score_version` | Stamped on every row. Change it whenever you change a weight, threshold or signal |
| `exclusions` | Any true condition excludes the account (tier "Excluded"). Checked first, before anything else |
| `floor` | Checked in order. The first false one stops the row (tier "Below floor") with its label, or "missing data: field" if the cell was empty. Put the cheapest checks first |
| `floor_overrides` | Optional. If any is true, a floor failure is recorded as "overridden: ..." and the account carries on. Use for a person's "work first" call. Exclusions still win |
| `derived` | `"name": ["a", "b"]` computes a ÷ b. Usable by filters and signals |
| `filters` | `"name": {"field": ..., "bands": [[min, max, "label"], ...]}`. Min inclusive, max exclusive, `null` for no max. No points |
| `plays` | First play whose `when` conditions all hold. If none match, the row's `play_hint` column, else "unassigned" |
| `flags` | Conditions that add a note (e.g. "being acquired") without changing the score |
| `elevation` | Optional. `[{"from": 2, "min_score": 40, "to": 1}, ...]`. Needs a `static_tier` column (1 is highest). Signals only raise the tier; outputs `effective_tier` and `elevation_reason` |
| `caps` | `"group": max` for each signal `cap_group` |
| `combined_caps` | `{"groups": [...], "cap": n}` trims several groups together, for signals that measure the same pressure |
| `tiers` | Checked in order. `{"name", "signal"}` matches if that signal fired; `{"name", "min"}` matches if score ≥ min |

## signals.json

| Key | Meaning |
|---|---|
| `id` | Short name, shown in `signals_fired` |
| `label` | Plain-English description |
| `category` | For your reports: hiring, event, intent, social, competitive, financial, pressure, human review |
| `points` | Points when it fires |
| `cap_group` | Signals in one group share a cap from `scoring.json` |
| `status` | `live` scores. `parked` (waiting on data) and `inactive` (kept for the schema) score nothing |
| `when` | Conditions that must all hold |
| `requires` | Extra gate conditions (e.g. "is a software company" for launch pace) |
| `date_field` | The column holding the signal's date (YYYY-MM-DD). The signal doesn't fire without a valid date |
| `window_days` | The signal expires this many days after its date |
| `sentence` | The opening line when this is the strongest signal. `{column}` is filled from the row; dates read as "16 October 2026" |
| `copy_safe` | Default true. Set false for anything that must never appear in copy (website visits, internal reviews, ratios, incidents). It still scores and shows in `caller_context` |

Snapshot signals (hiring pace, ratios) have no event date, so date them with `counts_checked`, the day the counts were taken. If the data isn't refreshed, they expire.

## Accounts CSV

One row per account. Empty cells are missing, never zero. Dates are YYYY-MM-DD. The scorer stops with a list if the config reads a column the CSV doesn't have.

| Column | Required | Meaning |
|---|---|---|
| `company`, `domain` | yes | Name and main web domain |
| `source`, `source_detail` | yes | Where the row came from (for reporting which sources produce meetings) |
| `is_customer`, `open_deal`, `is_competitor`, `do_not_contact` | yes | Exclusions. Partners and investors go in `do_not_contact` |
| `industry_approved` | yes | A person's yes after reviewing fit |
| `headcount`, `buyer_count`, `served_count` | for the floor | Counts from a people-data API, or by hand (see chapter 4) |
| `open_served_roles`, `counts_checked` | for hiring pace | Job postings in the served team, and the date they were counted |
| `review`, `review_date` | optional | A person's call: `work_first`, `worth_a_look` or `skip` |
| `play_hint` | optional | Play to use when the filters can't decide (e.g. an overridden account with no counts) |
| One column per signal input | per signal | Whatever your `when`, `requires` and `date_field` name |

## Output columns

`excluded_reason`, `floor_fail`, the derived and filter fields, `play`, `score`, `tier`, `flags`, `signals_fired`, `opening_line` (the strongest copy-safe, dated signal; empty means there's nothing safe to open an email with), `caller_context` (every fired signal, strongest first), `effective_tier` and `elevation_reason` (when `elevation` is set) and `score_version`. Rows are sorted by play, then tier, then score.

The scorer warns when more than a quarter of 20 or more scored accounts land in the top numeric tier.
