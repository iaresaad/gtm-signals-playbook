# Example 2: compliance automation SaaS (made up)

A fictional company, here to show what changes when the pain is different. It sells software that gets B2B SaaS companies through SOC 2 and ISO 27001 and keeps them compliant. The scorer and the method are identical to example 1. The floor, the plays, the signals and the messaging aren't.

## The pain

A 200-person SaaS company loses a six-figure enterprise deal because it has no SOC 2 report. The one security person (often an engineer with a second job) spends weeks collecting evidence in spreadsheets and answering 300-question security questionnaires. It gets worse when the company moves upmarket, enters a regulated sector or a new region, or brings in a security leader who wants it fixed.

## What changes compared with example 1

| | Sales enablement (example 1) | Compliance (example 2) |
|---|---|---|
| Pain grows with | Headcount growth (more reps to ramp) | Deadlines: deals, audits, regulations |
| Lead signals | Hiring sellers, enablement job posts, launches | Enterprise AE hiring, "SOC 2 in progress" on the trust page, GRC job posts, new security leader |
| Floor | Enablers ≥ 1, sellers 20 to 1,000 | 50 to 3,000 employees, 10+ engineers. No minimum security team: zero is the best case for Play A |
| Plays split on | Team structure (one enabler or a team) | Certification status (first certificate or scaling) |
| Sensitive signal | None | Public security incident: scores 10 as caller context, never mentioned in copy |
| Who to contact | Enablement doer, then leader | Small: CTO or VP Engineering. Mid: head of security or GRC lead. Plus the sales leader whose deals are blocked |

## Plays

| | Play A: first certification | Play B: scale compliance |
|---|---|---|
| Who | No SOC 2 yet, starting to sell to enterprises | Has SOC 2, adding frameworks, regions or regulated customers |
| The problem | Deals stall at security review | Every new framework or region multiplies evidence work |
| Strongest signals | Enterprise AE hiring, trust page "in progress", funding | GRC role posted, EU expansion, regulated customers, new CISO |
| Contact first | CTO / VP Engineering, then VP Sales | Head of security / GRC lead |

## Running it

```
python3 ../../tools/score.py --config scoring.json --signals signals.json --accounts accounts.csv --today 2026-12-09
```

Three of the four scored accounts land on exactly 65 with completely different signals. That's the "everything scores the same" problem from chapter 3: on a real list, widen the gaps between points, or split the deals cap so a trust-page "in progress" (a dated, deal-blocking fact) outranks generic regulated-sector exposure.

## Messaging, same frameworks, different facts

**Email, Play A, to a CTO:**

> Kestrel Ledger has three enterprise AE roles posted, and the trust page lists SOC 2 as in progress.
>
> Enterprise security reviews usually land on whoever wrote the infrastructure, which turns into weeks of screenshots. With evidence collected automatically from your cloud and HR tools, the audit window can start in a month.
>
> <Customer> went from kickoff to SOC 2 Type I in 7 weeks.
>
> Want me to send the readiness checklist we'd run against your current stack?

Fact paragraph: dated and specific. Pain paragraph: the work it creates for this reader, then the outcome. Proof: one customer, matched. Ask: send_plan.

**LinkedIn DM1, to a head of security:**

> Hey Sam, I've had a lot of conversations with security leads at Series B companies lately and wanted to reach out to you too.
>
> One theme came up in nearly every one: the sales team promises a customer a completed questionnaire by Friday, and the security lead finds out on Thursday. Most of them told me questionnaires eat more of their week than actual security work.
>
> Made me wonder if it's the same for you, or whether you've cracked it?

**Call opener, VP Sales:** "You've posted three enterprise AE roles since September. When an enterprise prospect asks for a SOC 2 report today, what do your reps tell them?"

Never in any of these: the incident, the headcount, "I noticed".
