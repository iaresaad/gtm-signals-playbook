# 23. Attribution, targets and the weekly report

Chapter 10 measures the sending machine. This chapter measures the whole engine, in front of people who will challenge the numbers.

## Write the definitions first

One page, agreed with sales leadership and finance, loaded into every report. Template: [`templates/definitions.md`](../templates/definitions.md). The ones that caused disputes for us:

| Term | Definition we used |
|---|---|
| Lead source | The signal that created the lead |
| Deal source | The channel used to book the meeting. Never used to size the engine |
| Engine-originated | A deal carrying a lead signal, plus agency-sourced deals |
| Origination vs booking credit | Origination to whoever created the lead. Booking credit to whoever booked it |
| Pure cold | No signal on the contact and no earlier deal on the account |
| SQL | The meeting was held and the deal is still open, or was lost after the first meeting. Disqualified after the first meeting is flagged, not counted. A missing amount does not exclude a deal |
| Month | The month the meeting was booked. For agency deals, the month the deal was created |
| Exclusions | Named deals leadership has ruled out, listed with the date and who decided |

We chose a deliberately loose SQL. A tight one hides real conversations. Either is fine if it is written down and never changes mid-quarter.

## The target

A monthly SQL number for the engine, split by channel: SDRs, agency, exec outreach. Track each channel on its own line. Keep it separate from anyone's commission. AEs working their own signal leads are reported next to it, not inside it.

## The weekly report

Sent on the same day every week. Short enough to read in two minutes.

| Section | Rule |
|---|---|
| Where we are | Four to six lines. Movement since last week only. No since-inception totals, no twelve-month trends |
| By channel | Meetings booked, SQLs against target, month to date and last month final |
| Later stages | Deals closed or moved forward, by name, linked to the CRM record |
| Unworked signals | How many, with whom, and what will be redistributed |
| Next week | What changes and how. Leadership asked for the how, not the hope |
| Narrative | Internal, external, next week. Blend in the reps' written updates |

One dashboard at one link, refreshed in place every week. People bookmark it. A new link each week trains them to stop looking.

Write it plainly. A report that reads as machine-written gets skimmed.

## Verify before sending

- A second pass re-pulls every number from the source and compares.
- Check typed sources against the system-written signal fields ([16](16-leads-and-funnel.md)).
- Watch for workflow-changed values. A deal amount changed by an automation the night before will not match yesterday's draft.
- **Never carry a stale number forward**, even labelled. If a figure is not available this week, say so.
- Say what the data cannot show.

## Disputes we had, so you can skip them

- Sizing the engine by deal source. It undercounts warm leads booked by phone and overcounts cold.
- Counting a deal a rep self-sourced as engine-originated because its deal source said outbound.
- A placeholder owner showing up as a real rep.

## The monthly room

For an all-hands or board slide: one line on what the slide shows, one line on why it matters. Two to three minutes in total. Show meetings by source, the deals in flight, and what is next.

## Fill in

[`templates/definitions.md`](../templates/definitions.md) and [`templates/weekly-report.md`](../templates/weekly-report.md).
