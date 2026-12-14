# 15. The whole engine on one page

Chapters 0 to 14 describe one machine: find companies with the pain, score them, write to them. That machine is one input. This part covers the rest: every way a lead arrives, everyone who works it, and the one funnel that measures all of it.

## The shape

```
Lead sources  →  Lead (one person, one reason)  →  Owner  →  Touches  →  Meeting  →  SQL  →  Won
(signals and        chapter 16                    ch 17     ch 18-22     ch 19      ch 23
 no-signal lists)
```

Everything upstream of the lead is a **source**. Everything downstream is a **channel** doing the work. Keep the two apart in your data ([16](16-leads-and-funnel.md)), or you will never know what actually produced a meeting.

## Lead sources

| Family | Sources | What the person did |
|---|---|---|
| Touched the product | Product sign-up, returning user | Used it |
| Raised a hand | Form, content download, webinar or event sign-up | Asked for something |
| Watching | Engaged with your posts, engaged with a competitor's posts, visited the website, review-site activity | Showed awareness |
| History | Lost deal recycled, customer referral, reply to exec outreach | Already knows you |
| No signal | Cold outbound from the tiered account list | Nothing. The company fits |

One value per source, set by the system, never typed by a rep. How to work each one is in [18](18-working-each-source.md).

## Channels

| Channel | Works which leads | Chapter |
|---|---|---|
| AEs | Their own signal leads | [17](17-routing-slas.md) |
| SDRs: calls and sequences | Backlog, recycled deals, leads AEs did not work, tiered cold accounts | [19](19-calls-that-book.md), [20](20-sdr-team.md) |
| Automated email and LinkedIn | Scored cold accounts | [6](06-messaging.md) to [8](08-always-on-ops.md) |
| Exec outreach | Senior peers of the exec | [22](22-other-plays.md) |
| Agency | Lists you cut for them | [21](21-agencies.md) |
| Events, gifting, launches | Named audiences | [22](22-other-plays.md) |

## What the engine build taught us

These held across about six months of leads. The exact figures stay private. Measure your own before trusting ours.

- **Signals were about half of all leads and well over half of qualified pipeline.** Cold lists make volume. Signals make pipeline.
- **Product signals booked meetings at several times the rate of cold.** If you have a free tier, start there.
- **Awareness signals had the best company fit and the lowest intent.** Most went nowhere, and the largest deal in the period started from one. Work them with patience, not volume.
- **Recycled lost deals turned into qualified deals more often than any other larger source.** People who come back have a reason.
- **Small companies were a small share of leads and a large share of meetings.** You reach the decision maker directly.

## Where to start

| You have | Build first |
|---|---|
| A free tier or trial | Product sign-up leads, same-day calls ([18](18-working-each-source.md)) |
| Inbound forms and content, no product-led motion | Hand-raise leads with a chase ladder ([17](17-routing-slas.md)) |
| Lost deals older than six months | A recycle queue for one SDR |
| None of the above | The cold machine in chapters 1 to 12, with calls on the top tier |

Then add one source at a time. A source you cannot yet measure to SQL is not finished.

## Fill in

Copy [`templates/lead-source-register.csv`](../templates/lead-source-register.csv). One row per source: what creates it, who owns it, how fast it must be worked, and the opening line.
