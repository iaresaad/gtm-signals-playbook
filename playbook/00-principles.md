# 0. Principles

Every later chapter applies these. When a decision isn't covered anywhere, decide it with these.

## 1. Three kinds of rule: floor, filters, points

Keep them separate.

- **Floor:** pass or fail. "Could this company ever buy?" A company that fails is excluded, not scored zero. Example: at least one person in the buyer function and at least 20 people in the team the product serves.
- **Filters:** no points. They decide which play an account belongs to and how you pitch it. Example: team size decides whether you sell "your first platform" or "replace your five tools".
- **Points:** only evidence that the company has the problem now, or is shopping. Example: they posted a job for the role your product makes easier.

The common mistake is giving points for company shape ("500 employees: +10"). Shape tells you who could buy. It says nothing about who needs to buy this quarter. Once you put shape in the score, your biggest accounts float to the top whether or not anything is happening there.

## 2. Every row carries a reason to contact them now

If you can't write one sentence with a date in it ("posted a Revenue Enablement Manager role on 16 October"), the account isn't ready for outreach. It waits in the list until a signal fires. The strongest signal becomes the opening line of the email and the first thing the caller says.

## 3. Gates protect spend

Every paid step has a condition that must be true before it runs. The cheap checks go first and the expensive ones only run on rows that passed them. In our build, counting the buyer team cost 0.2 credits and ran first; if it found nobody, the seller count (0.5 credits) never ran. See [09-spend-control](09-spend-control.md).

## 4. Formulas for rules, AI for judgement

A formula is free, repeatable and testable: counts, flags, scores, tiers, templates and copy checks. AI goes on the three or four steps that need judgement (is this industry a fit? what does this news article say? draft the email; does this draft read well?). AI returns JSON, and a formula checks that JSON before anything uses it.

## 5. One writer per field

Each field is filled by exactly one thing: a source, a formula, an enrichment, or a person. Two automations writing the same column will overwrite each other, and you won't notice for weeks. Human fields (approved, replied, call outcome) are never written by automation.

## 6. People own the two judgement calls

1. **Is this company a fit?** An AI proposes, a person approves, before money is spent on that account.
2. **Is this OK to send?** A person approves the first batch of every new campaign. After that, automated checks hold anything unusual, and a person reviews the held rows.

Everything else can run unattended.

## 7. Score only what can fire

If half your points come from signals you can't collect yet (no social listening tool, no website visitor tool), your scores are compressed into the bottom half and tiers stop meaning anything. Keep a full model on paper, and run a cut-down model that scores only live signals. Switch signals on as the data arrives.

## 8. Stamp versions on everything

Every score carries `score_version`. Every email carries the prompt version and the variant it used. When you change a weight or a prompt three weeks in, you need to know which rows came from the old version.

## 9. Read the vendor docs before writing a call

Never guess an API parameter. Read the docs, note the endpoint and the page you read it on, then write the call. Guessed parameters fail silently: the API ignores them and returns a broader, more expensive result.

## 10. Files and logs over memory

Inputs, outputs, decisions and exclusion lists live in files, with dates. Every automated action (a lead stopped, a lead pushed, a reply seen) goes in a log with who, what, when and why. When someone asks "why did this person get two emails?", the log answers it in a minute.
