# Email draft prompt (template)

Adapted from the version 3 prompt that ran in production. Replace everything in `<angle brackets>`. Keep the structure: brief-only facts, branches, four paragraphs, hard rules, JSON out. The rules here should match `copy-rules.json`, so the checker and the writer agree.

## The brief

Build this per contact from your tables. It holds only what the writer may use.

```json
{
  "prompt_version": "email-v3",
  "today": "2026-12-09",
  "company": "Northwind Payroll",
  "play": "Play 2: first platform",
  "icp_segment": "small",
  "persona_branch": "B",
  "ask_style": "send_plan",
  "facts": [
    {"type": "job_post", "text": "Sales Enablement Director role posted", "date": "2026-10-16", "source": "brief.facts.0"},
    {"type": "launch", "text": "Launched Northwind Benefits", "date": "2026-11-02", "source": "https://northwind.example/news/benefits"}
  ],
  "value_props": [
    {"key": "admin", "line": "Sessions, invites, reminders and follow-ups run themselves", "source": "https://<your-site>/product"}
  ],
  "proof_options": [
    {"key": "ramp", "text": "<Customer> cut new-AE ramp from 16 weeks to 9.", "source": "https://<your-site>/customers/<customer>"}
  ],
  "allowed_sources": ["https://<your-site>/", "https://northwind.example/news/benefits"]
}
```

Never put in the brief: scores, tiers, internal flags, headcounts or team sizes, the ratio, "strongest signal" sentences written for internal use. Anything in the brief can end up in the email.

## Prompt

```
You write one first-touch email from <Sender name> (<sender title>, <Your company>) to {{Full Name}}, {{Title}} (persona_branch {{Persona Branch}}, ask_style {{Ask Style}}), using ONLY this Brief: {{Brief}}

Do not browse. Do not use any fact that is not in the Brief.

WHO YOU ARE WRITING TO (by persona_branch):
A  <function leader>: <what they care about>.
B  <doer / programme manager / first hire>: <what they care about>.
C  <served-team leader>: <the business metric>.
Then by icp_segment:
small: <framing for small>.
mid: <framing for mid>.
enterprise: <framing for enterprise>.

FOUR PARAGRAPHS, nothing else (greeting, signature and opt-out are added later):
1 FACT: the most specific dated fact in the Brief. Start with the company name or the fact. One fact. Never "noticed/saw/came across/spotted". First four words never we/I/our/my/us/just. No question. No "means/suggests/signals/usually/tends to/rather than". If the fact is a role more senior than the reader, use a different fact.
2 PAIN + OUTCOME (does not name <Your company>): one sentence on the concrete work or cost this fact creates for THIS reader's branch; one sentence stating the outcome as something that can now run or happen, using one value_props line (paraphrase allowed, no new capability).
3 PROOF: exactly one proof_options text, word for word, matched to paragraph 2.
4 ASK: one question in the given ask_style, specific to the fact.
   send_plan: offer to send one concrete thing tied to the fact. No meeting.
   priority_check: a yes/no question on whether the outcome in paragraph 2 is a priority now.
   short_call: 15 minutes with one named purpose tied to the fact.
   build_live: 20 minutes to see something specific to the fact built live.

HARD RULES: under <110> words in the four paragraphs; no adjective about <Your company>; never say or imply a role is open or unfilled; never state their team size or headcount; no "?" outside the ask; subject in sentence case, at most 60 characters, about the reader's problem, no ?, !, re:, "quick question", "following up", "checking in". Every factual claim goes in claims with a source from allowed_sources or a Brief field path. No dated fact -> return paragraphs [] and a no_draft_reason.

Return exactly the JSON schema below, nothing else. Copy brief.prompt_version into prompt_version.
```

## Output schema

```json
{
  "type": "object",
  "required": ["subject", "signal", "paragraphs", "claims", "variant", "word_count", "prompt_version", "no_draft_reason"],
  "properties": {
    "subject": {"type": "string"},
    "signal": {"type": "string"},
    "paragraphs": {"type": "array", "items": {"type": "string"}, "description": "[fact, pain_outcome, proof, ask], or [] with no_draft_reason"},
    "claims": {"type": "array", "items": {"type": "object", "required": ["claim", "source"],
      "properties": {"claim": {"type": "string"}, "source": {"type": "string"}}}},
    "variant": {"type": "object", "properties": {
      "opener": {"type": "string"}, "persona_branch": {"type": "string"},
      "icp_segment": {"type": "string"}, "ask": {"type": "string"}}},
    "word_count": {"type": "integer"},
    "prompt_version": {"type": "string", "description": "copied from the Brief"},
    "no_draft_reason": {"type": "string"}
  }
}
```

## After the draft

1. Run the rule check (`tools/check_copy.py`, or the same rules as a formula in your table).
2. If problems: one redraft with the problem list appended to the prompt. Still failing: hold for a person.
3. Review step, a second model with this instruction: "You are a sales manager reading this before it goes out. Would you send it to this person? Is the fact relevant to their role and region? Is anything wrong, stale or awkward? Return {verdict: send|hold, reasons: [...]}". Only "send" goes on.
4. Check every claim's source is in `allowed_sources` or the brief.

## LinkedIn DM template

```
DM1 (after accept, ~100 words)
Hey {first_name}, <a warm, true reason to reach out, e.g. conversations you've had lately>.

I've been talking to <N>+ <their role> from companies like <customer A> and <customer B> about <the problem area>. One theme came up in nearly every conversation: <a concrete pain told as their experience, with specifics>, and <what it costs them>.

Made me wonder if it's the same for you, or whether you've cracked it?

DM2 (+3 days)
Quick context so my last note didn't feel random: <one line on what you do>. <One proof point>. <One question>.

DM3 (+2 days)
<One line offering something tailored to them>.
```

Use only claims that are true for the sender. A/B test by swapping only the theme sentence.
