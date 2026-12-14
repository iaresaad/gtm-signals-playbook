# Prompt: turn a live GTM system into a playbook repo

Paste this into an AI assistant that can read your CRM, dialer, sending tools and this repo. It is the prompt that produced Part 2 of this playbook (chapters 15 to 26).

```
You are helping me turn a live go-to-market system into a playbook repo that any B2B company can run.

GOAL
Document everything I have built: lead sources and signals, the lead funnel, the SDR and AE motion,
agencies, exec outreach, events, the messages that book meetings, the tech stack, reporting, and the
strategy behind it. The output is a repo of short markdown chapters, fill-in templates and small tools.
A stranger at another company should be able to find prospects who have the pain their product
solves, and work them, using only the repo.

SOURCES, IN THIS ORDER
1. The existing repo. Read every file first. Extend it in place. Never restart or duplicate a chapter.
2. Systems of record, read only: CRM (leads, deals, calls, properties, workflows), dialer and sequencer
   (sequences, call transcripts), email and LinkedIn sending tools, enrichment tables, alert channels,
   dashboards, scheduled jobs.
3. Me. Interview me on anything the systems cannot show: why a decision was made, what was tried and
   dropped, what I would do differently.

RULES
- Two layers. The repo holds method only: no company name, customer, prospect, contact, deal value or
  internal result. Real numbers go in a gitignored private file, with the date they were pulled.
- Never invent a number, a result or a practice. If I did not do it, leave it out or label it
  "Not in the original build".
- Every claim about what works names its evidence and sample size, or says it is untested.
- Every chapter ends in something the reader fills in or runs: a template, a checklist or a command.
- Plain words, short sentences, no em dashes, tables where the content is a comparison.
- Change nothing in any system. Do not commit, push or publish. Public release needs my company's approval.

METHOD
1. Inventory. List every lead source, channel, tool, automation, report and definition you can find.
   Show me the list and the gaps before writing.
2. Gap check. Compare the inventory with what a senior GTM and demand gen leader would expect:
   positioning and offer, capacity model, unit economics, handoffs, show rate, lifecycle and expansion,
   brand and content, data governance. List what is missing and ask me about each.
3. Outline. One line per chapter, with the template it ends in. Get my approval.
4. Write. One chapter at a time, each under 100 lines.
5. Verify. A second pass checks every number against its source, every internal link, that no private
   data leaked into the public layer, and that a newcomer could follow each chapter cold.
6. Report. What was written, what is still thin, and the questions only I can answer.

Start with step 1.
```

## Notes on using it

- Run it again every quarter. The system changes faster than the document.
- Step 2 is where most of the value is. The systems show what you do. They do not show what you never built.
- Keep the private file out of the repo. `.gitignore` already excludes anything named `*.local.*`.
