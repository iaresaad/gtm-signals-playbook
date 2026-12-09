# 6. Messaging

The signal does the heavy lifting. A message that leads with a specific, dated fact about the reader's company gets read. A message that leads with your product gets deleted.

## Email: four paragraphs

1. **Fact.** The most specific dated fact you have. "Acme posted a Revenue Enablement Manager role on 16 October." Start with the company name or the fact, not with "I" or "we".
2. **Pain and outcome.** One sentence on the work or cost this fact creates for this reader. One sentence on what can now happen, taken from your product's real value props. Don't name the product.
3. **Proof.** One customer result, word for word from an approved list, matched to the pain in paragraph 2 (ramp pain gets the ramp story; admin pain gets the admin story).
4. **Ask.** One question, specific to the fact.

Under 110 words across the four paragraphs. Plain text. The subject is sentence case, under 60 characters, about the reader's problem.

### Ask styles

Rotate the ask by contact so the same call to action doesn't go to everyone, and record which one each contact got.

| Style | Example |
|---|---|
| send_plan | "Want me to send the 30-day plan we'd draft for the new manager hire?" |
| priority_check | "Is shortening ramp for AEs selling both product lines a priority this quarter?" |
| short_call | "Open to 15 minutes next week on where ramp stalls after the acquisition?" |
| build_live | "Worth 20 minutes to see that onboarding plan built live?" |

### Hard rules we enforced

These came from reviewing real drafts. Adapt them, but keep the idea that rules are checked by code, not by hoping the AI follows them.

- Never "noticed", "saw", "came across", "spotted". State the fact.
- First four words aren't "we", "I", "our", "my", "just".
- No question outside the ask.
- No interpretation words in the fact paragraph ("means", "suggests", "signals", "usually", "tends to").
- No adjectives about your own product ("leading", "innovative", "powerful", "seamless", "AI-native").
- Never say a role is "open" or "unfilled". By the time they read it, it may be filled, and they'll know your data is stale.
- Never state their team size or headcount back to them. It reads as surveillance. Posting counts from public job boards are fine.
- Don't open with a role more senior than the reader ("you're hiring your new boss").
- Every factual claim cites a source: a URL from an allowed list, or a field in the brief.

[`tools/check_copy.py`](../tools/check_copy.py) checks the mechanical ones.

## LinkedIn: a peer's note, not a pitch

LinkedIn messages that read like email get ignored. The format that worked:

**Connection request:** no note.

**DM1 (a day after they accept), about 100 words, three short paragraphs:**

1. A warm reason to reach out (conversations you've been having lately).
2. Research credibility, then one theme: "I've been talking to 20+ people in your role at companies like [two recognisable customers] about what's keeping them busy. One theme came up in nearly every conversation: [a concrete pain, with specifics, told as their experience]."
3. A soft close that gives them an out: "Made me wonder if it's the same for you, or whether you've cracked it?"

No product name, no link, no meeting ask in DM1.

**DM2 (+3 days):** brief context so the first note doesn't feel random, one proof point, one question.
**DM3 (+2 days):** one line offering something tailored.
**Then** like a recent post and end. A reply stops the sequence.

Only claim what's true. If the "20+ conversations" line belongs to one persona, don't stretch it to another; change the theme instead. To A/B test, keep the frame identical and swap only the theme sentence. Run one campaign per persona, so each campaign's copy stays consistent.

## Call openers

The caller opens with the fact and a question the person can answer.

- **To the person doing the work:** "Acme has posted 12 sales roles since September. Who's carrying the scheduling and follow-ups for those onboarding cohorts right now, you?"
- **To the function leader:** "Acme announced the [acquisition] on [date]. Has time to ramp moved in the last two quarters?"
- **To the sales leader:** "Acme has been hiring AEs hard since August. How long does a new AE take to close a first deal today?"

Log every objection in the prospect's own words. That list improves the script, and later becomes your best messaging source.

## The AI drafting chain

```
Brief (facts only) → Draft (AI) → Rule check (formula) → one redraft if it fails → Review (AI) → Send Ready
```

**The brief** holds only what the writer may use: play, segment as a word (never counts), today's date, dated facts with their sources, value-prop lines, approved proof texts, allowed source URLs. If it isn't in the brief, it can't be in the email. Keep scores, internal flags and headcounts out of the brief, or they leak into copy.

**The draft prompt** (template in [`templates/email-prompt.md`](../templates/email-prompt.md)) returns JSON: subject, paragraphs, claims with sources, the variant used, the word count. No dated fact means no draft, with a reason.

**The rule check** is a formula that returns a list of problems. Empty list means pass. One automatic redraft with the problems fed back. Still failing means held for a person.

**The review** is a second AI acting as a sales manager reading before send: does it make sense for this person, is the fact relevant to their role, would you be embarrassed if it was forwarded? It returns send or hold with reasons. Only "send" becomes Send Ready.

### Why first drafts read "just alright"

From a review of our first 122 drafts:

1. Every contact at an account got the same fact and pain line. Write per person, using their branch.
2. The pain line was a truism ("gives sellers more to learn") with no cost in time, ramp or pipeline.
3. The reader never learned what the product does.
4. The proof didn't follow from the pain.
5. The ask offered nothing ("how does onboarding run today?").
6. Stale facts, or a fact from the wrong region.

Version 3 of the prompt fixed these with persona branches, a value-prop outcome in paragraph 2, proof matched to it, and the ask styles above.

## Follow-ups

Same thread. Step 2 after 3 days with a different proof point. Step 3 after 4 more days, a short close. Stop on reply.
