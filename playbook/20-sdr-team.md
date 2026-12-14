# 20. The SDR team

The scoring machine produces a queue. This chapter is about the people who work it.

## What SDRs own

| Queue | Where it comes from |
|---|---|
| Signal backlog | Leads on unowned accounts ([17](17-routing-slas.md)) |
| Recycle | Lost deals brought back |
| Reassigned leads | Signal leads an AE left for six days |
| Stacked accounts | Accounts with several signals and no lead yet ([16](16-leads-and-funnel.md)) |
| Tiered cold accounts | The scored account list, round robin, customers and open deals removed |

Order matters. Warm queues first, every day. Cold fills the remaining time.

## Sequences

- **One sequence per lead source.** The first line differs by source, so the sequence does too.
- **A call-only sequence** for leads where the phone is the whole motion.
- **The lead's sequence shows in every call log.** That is how you later tie a booked call to the source and script that produced it.
- Steps, spacing and copy rules follow [6](06-messaging.md) and [7](07-channels-sending.md).

The person who owns the engine writes the sequences for SDRs and for AEs, and trains both. If each rep writes their own, you cannot compare results.

## Rhythm

| When | What |
|---|---|
| Daily | Clear the chase channel. Work warm queues. Then cold |
| Weekly | Each SDR sends a short written update. Format in [`templates/sdr-weekly-update.md`](../templates/sdr-weekly-update.md) |
| Weekly | Team sync: what booked, what did not, one script change |
| Every two weeks | Call review ([19](19-calls-that-book.md)) |
| Monthly | Commission, from the same definitions the report uses |

The weekly written update is blended into the report that goes to leadership ([23](23-attribution-reporting.md)). Reps see context the numbers miss.

## What to measure

Per rep, per week, and by lead source:

`dials → connects → conversations → meetings booked → meetings held → SQLs`

Watch the ratios, not the totals. More dials with fewer meetings means the list or the opener is wrong, not the effort.

## Credit

Write these down before the first dispute ([`templates/definitions.md`](../templates/definitions.md)).

- A meeting an AE books from a signal: origination belongs to the engine, booking credit to the AE.
- A lead an agency was meant to book and an SDR chased down: the SDR gets it, and the deal is retagged to the SDR's channel.
- A deal with an inbound request and no lead record can still be credited to a rep, but only with a named approver. Log the approval.

Pay commission from the definitions the report uses. If comp and the report count differently, reps follow comp.

## Onboarding

Week one: the field guide ([`templates/new-rep-field-guide.md`](../templates/new-rep-field-guide.md)), the lead stages, the chase ladder, and ten recorded booked calls. A new rep should be able to say what each source means and how to open before making a dial.

## Hiring

Our loop: a screen with the hiring manager, a practical assignment, a round with the founder, and a final round in person with the team and the sales leader. The assignment matters most. It is the only stage that looks like the job.

## Tools

A dialer with recording and transcripts, sequences that log to the CRM, and a lead view filtered by owner and stage. Test mobile coverage before promising a calling motion ([13](13-architecture-stack.md)).
