# Messaging frameworks

Fill-in frameworks for each channel and step. Each one is a structure plus rules plus a worked example from both example companies. Chapter [06](../playbook/06-messaging.md) explains why they work; this page is the one to keep open while writing.

## How the frameworks fit together

```
Signal (dated fact) ──► Email 1: fact → pain + outcome → proof → ask
                         │ +3 days
                         ├► Email 2: same thread, second proof, new angle on the same fact
                         │ +4 days
                         └► Email 3: short close
Connect (no note) ──────► DM1: peer insight → DM2: context + proof → DM3: tailored offer → like a post
Hot / Priority ─────────► Call: fact → question they can answer → qualify → next step
Reply anywhere ─────────► stop everything else, human takes over
```

Every touch uses the same fact. A prospect who sees an email, a LinkedIn note and a call about three different things hears noise.

---

## 1. First email: Fact, Pain + Outcome, Proof, Ask (FPPA)

| Paragraph | Job | Rules |
|---|---|---|
| Fact | Show you know something specific and recent | Dated. Starts with their company or the fact. No "noticed/saw". No interpretation |
| Pain + outcome | Name the work it creates for this reader, then what can happen instead | Their branch's pain. Outcome from a real value prop. Don't name your product |
| Proof | Show it worked somewhere similar | One customer result, word for word, matched to the pain |
| Ask | One easy question | Use an ask style; specific to the fact |

Under 110 words. Subject: sentence case, under 60 characters, about their problem.

**Fill-in:**

```
Subject: <their problem, tied to the fact>

<Company> <did dated thing> on <date>.

<The concrete work this creates for a <persona>>. <What can now happen instead>.

<Customer> <result with a number>.

<Ask in one of the four styles>
```

**Example 1 (enablement, branch B, a programme manager):**
> Northwind launched Northwind Benefits on 2 November.
>
> Every rep now has a second product to learn, and the sessions, invites and reminders for that land on your desk. With the admin automated, launch training can be running in the first week.
>
> <Customer> cut new-AE ramp from 16 weeks to 9.
>
> Want me to send the two-week launch training plan we'd run for Northwind Benefits?

Northwind also posted a Sales Enablement Director role on 16 October, but that's this reader's future boss, so the launch is the better fact for them. The same role is a good opener for the VP Sales (branch C).

**Example 2 (compliance, CTO):** see [examples/security-compliance-saas](../examples/security-compliance-saas/README.md).

### Persona branches

Write the pain sentence per branch. Same fact, three readers:

| Branch | Reader | Pain sentence pattern | Example (enablement) |
|---|---|---|---|
| A | Function leader | Keeping quality at the new pace without adding people | "Onboarding three cohorts a quarter with the same team usually means the programme gets thinner each time." |
| B | Doer | The admin and busywork on their desk | "Every new cohort means another round of invites, reminders and chasing completions." |
| C | Served-team leader | The business metric | "Each new AE's first deal is the number that decides whether the hiring plan pays back." |

### Ask styles

| Style | Pattern | Best for |
|---|---|---|
| send_plan | "Want me to send <a concrete thing tied to the fact>?" | Doers, first touch. Lowest effort to say yes |
| priority_check | "Is <the outcome> a priority this quarter?" | Leaders. Easy yes/no |
| short_call | "Open to 15 minutes next week on <one named purpose>?" | Hot accounts, warm leads |
| build_live | "Worth 20 minutes to see <their thing> built live?" | Products that demo well |

Rotate per contact and record which one went out.

---

## 2. Follow-up emails

**Email 2 (+3 days, same thread):** a second proof point that hits a different pain, one line, one question.

```
<Second customer> had the same <situation> after <their event>: <result>.

<Question, different ask style from email 1>
```

**Email 3 (+4 days, same thread):** a short close that's easy to answer.

```
Should I close the loop on this, or is <the outcome> something to look at in <next quarter>?
```

No "just following up", no "bumping this", no guilt.

---

## 3. LinkedIn: the peer-insight sequence

| Step | Timing | Content |
|---|---|---|
| View profile | Day 0 | |
| Connect | +1 day | No note |
| DM1 | +1 day after accept | Insight note (below). No product, no link, no ask for a meeting |
| DM2 | +3 days | "Quick context so my last note didn't feel random": what you do in one line, one proof, one question |
| DM3 | +2 days | One line offering something tailored |
| Like a recent post | +3 hours | Only posts from the last 3 months |
| End | | A reply ends it at any point |

**DM1 framework (three short paragraphs, about 100 words):**

1. **Warm, true reason:** recent conversations, an event, a shared topic.
2. **Research and one theme:** "I've been talking to <N>+ <their role> from companies like <A> and <B> about <topic>. One theme came up in nearly every conversation: <a concrete pain with specifics>, and <what it costs them>." Told as other people's experience.
3. **Soft close with an out:** "Made me wonder if it's the same for you, or whether you've cracked it?"

**Tone:** first person, contractions, short paragraphs, plain words. Write it the way the sender talks. One campaign per persona so the theme stays right for the reader. A/B test by swapping only the theme sentence.

**Rule:** the "talking to N+ people" line has to be true for the sender. If it's only true for one persona, change the theme for the others instead of stretching the claim.

---

## 4. Call openers

```
<Fact with a date or number>. <A question about how it affects them that they can answer in one sentence>?
```

| Reader | Enablement example | Compliance example |
|---|---|---|
| Doer | "You've posted 12 sales roles since September. Who's carrying the onboarding scheduling for those cohorts, you?" | "Your trust page lists SOC 2 as in progress. Who's collecting the evidence right now?" |
| Function leader | "You announced the Brightwave acquisition on 30 September. Has time to ramp moved since?" | "You started hiring in Germany in September. Is ISO 27001 on the list for next year?" |
| Served-team leader | "You've been hiring AEs hard since August. How long until a new AE closes a first deal?" | "When an enterprise prospect asks for a SOC 2 report today, what do your reps say?" |

Then: qualify (is it a priority, who else cares, what have they tried), then one next step. Log objections in their words.

---

## 5. Warm-signal messages

When the reason is engagement (they reacted to a competitor's post, visited pricing), don't say how you know. Open with the topic they engaged with.

- Bad: "I saw you liked <competitor>'s post about onboarding."
- Good: lead with a company fact as usual, and pick the theme that matches what they engaged with.

---

## 6. Reply handling

A human answers every reply. Templates for the common ones, to edit each time:

| Reply | Response pattern |
|---|---|
| "Interested, send info" | Send the specific thing you offered, plus one question that books the call |
| "Not me, talk to X" | Thank them, ask if you can mention them to X, then write to X referencing the same fact |
| "Not now" | Ask when, set a reminder, stop all sequences |
| "We use <competitor>" | Ask what they'd change about it. Log it as competitive data |
| "Unsubscribe" / angry | Remove from everything, add to do-not-contact, no reply needed beyond confirming |

---

## 7. Checklist before anything sends

- [ ] Fact is dated and under 120 days old
- [ ] Fact is relevant to this reader's role and region
- [ ] No team size, headcount or "role is open"
- [ ] No "noticed / saw / came across"
- [ ] No adjectives about your product
- [ ] Proof matches the pain
- [ ] One question, at the end
- [ ] Every claim has a source
- [ ] Passes `tools/check_copy.py`
- [ ] Read once out loud. Would you send it to someone you'll meet at a conference next month?
