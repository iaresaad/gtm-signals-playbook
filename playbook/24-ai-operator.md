# 24. Running the engine with an AI operator

Chapters 6 and 13 use AI inside the pipeline: drafting, research, review. This chapter is about an AI assistant acting as the operator of the engine: reading the systems, running the checks and preparing the reports, with a person approving anything that leaves.

## What it reads, what it writes

| Reads | Writes |
|---|---|
| CRM: leads, deals, calls, properties | Drafts: emails, reports, lists, dashboards |
| Dialer: activity, transcripts | A direct message to the engine owner |
| Sending tools: campaign status, replies | Files in the repo and the working folder |
| Alert channels, dashboards, sheets | Nothing in the CRM. Nothing sent in anyone's name |

## Rules

1. **The CRM is read only.** The operator analyses and proposes. A person makes changes.
2. **Drafts, never sends.** Email goes to drafts for approval.
3. **A person approves messaging, patterns and trends.**
4. **The definitions file is loaded every run** ([23](23-attribution-reporting.md)). An operator that re-derives "what counts as an SQL" each week will drift.
5. **An independent second pass verifies numbers** before anything is shown.
6. **No stale statistics.** Missing data is reported as missing.
7. **It never signs in for you, changes a setting, or spends credits without a yes.**

## Jobs worth scheduling

| Job | Cadence | Output |
|---|---|---|
| Lead chase check ([17](17-routing-slas.md)) | Daily | A message: who to nudge and why |
| Signal stacking rank ([16](16-leads-and-funnel.md)) | Weekly | Ranked account list split by SDR |
| Weekly report ([23](23-attribution-reporting.md)) | Weekly | Refreshed dashboard and a draft email, ready to approve |
| Call review prep ([19](19-calls-that-book.md)) | Every two weeks | Booked calls tagged by opener, hook and objection |
| Commission workings | Monthly | A sheet per rep from the agreed definitions |
| Source health ([14](14-signal-tracking.md)) | Weekly | Fires per source, with drops flagged |

Each job is a written instruction plus a schedule. Keep the instruction in the repo so a change is a diff someone can read.

## Encode your quirks

Generic skills did nothing for us. What worked was writing our own system's oddities into each job: which field is typed by reps and unreliable, which owner name is a placeholder, which deals leadership excluded, which action silently changes a stage. Put these in [`templates/definitions.md`](../templates/definitions.md) under "Known quirks".

## Roll out in phases

| Phase | Who does the work |
|---|---|
| 1. Manual | A person runs the check by hand and writes down the steps |
| 2. Assisted | The operator runs it on request. The person reviews every output |
| 3. Scheduled | It runs unattended and delivers a draft. The person approves |

Do not skip to phase 3. Trust comes from phase 2 being boring for a month.

## Where it breaks

- A tool is signed out, or a connection lacks a permission. The job must say so, not guess.
- Browser automation gets throttled by the site. Slow down, capture what you have, retry later.
- A data source returns less than it shows. Check row counts against the screen.
- Two of your tools disagree. Report both numbers and the reason, never the average.

## Fill in

A `jobs/` folder with one file per scheduled job, each copied from [`templates/job-template.md`](../templates/job-template.md): purpose, sources, steps, output, who approves.
