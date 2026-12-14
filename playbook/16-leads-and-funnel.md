# 16. Leads, stages and stacking

A **lead** is one person at one company with one reason to talk to them. It lives in its own pipeline, separate from deals. A deal starts when a meeting is booked.

Why a separate object: contacts never close and deals start too late. Without a lead you cannot count what came in, who touched it, or what was left to rot.

## Creation rules

- **The system sets the source.** A workflow writes it when the signal fires. A rep never types it.
- **No leads on customers or open deals.** Those signals go to the account owner as context.
- **One open lead per person.** A second signal updates the lead and adds to the signal history.
- **A junk check.** No company and a free email address means review before anyone calls.
- **Every lead gets a tier** from the account ([14](14-signal-tracking.md)), so fit and timing travel together.

## Stages

| Stage | Means | Leaves when |
|---|---|---|
| Backlog | Created, parked for the SDR team | An SDR picks it up |
| New signal | Assigned, not yet touched | First logged activity |
| Recycle | A lost deal brought back, not yet touched | First logged activity |
| Working | Being attempted | A two-way conversation, or sequence ends |
| In conversation | The person has replied or spoken | Meeting booked, or it goes quiet |
| Meeting booked | A meeting is in the calendar. A deal is created | Terminal |
| On hold | Real interest, wrong time. Has a date to return | The date arrives |
| Disqualified | Wrong person, wrong company, or no | Terminal |

Know exactly which actions move a stage. In our CRM, commenting on a lead moved it to Working, so managers commented on the contact when nudging a rep. Small things like this corrupt the "untouched" count.

## Lead source is not deal source

This is the most common reporting error, and it changes who gets credit.

- **Lead source:** the signal that created the lead. "Product sign-up."
- **Deal source:** the channel used to book the meeting. "Outbound call."

A product sign-up booked on a cold call shows an outbound deal source. It is still a signal lead. Size the engine by lead source. If you size it by deal source you will count warm leads as cold outbound and miss everything booked by email.

## Do not trust a typed source

Where reps can edit the source, a meaningful share will be wrong. Keep three system-written fields on the contact and report from those:

| Field | Update rule |
|---|---|
| First signal | Set once |
| Most recent signal | Overwrite |
| All signals | Append |

"Pure cold" means no signal in any of the three **and** no earlier deal with the account. A recycled lost deal is not cold.

## Signal stacking

One signal is a hint. Several distinct signals on one account are a pattern.

1. Count every distinct signal per account across all sources: product, website, content, engagement, ads, CRM history.
2. Rank accounts by stack size, then by fit.
3. **Accounts with a strong stack and no lead or deal are the next best accounts to prospect.**
4. Split the list evenly between SDRs. Two motions: contact-level (the right person is known) and company-level (signals exist, no contact yet, so find the persona first).

Start with a manual weekly list. Automate only once reps trust the ranking.

## Slice everything by segment

Run every table in [23](23-attribution-reporting.md) for each size band as well as in total. In our build the smallest band behaved like a different business: different sources, faster yes, smaller deals. A blended number hides that.

## Fill in

[`templates/lead-source-register.csv`](../templates/lead-source-register.csv) and the definitions in [`templates/definitions.md`](../templates/definitions.md).
