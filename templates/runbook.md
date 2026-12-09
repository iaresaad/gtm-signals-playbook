# Runbook: [system name]

Keep this current. Someone who has never seen the system should be able to pause it, fix a stall, or add a source from this page.

Owner: ____  Last checked: ____

## How a row flows

1. A company lands in the accounts table with at least `domain`, `company`, `source`, `source_detail`.
2. Exclusions → industry approval (person) → floor checks → filters → signals → score → opening line.
3. Queued accounts create one contacts row per persona role.
4. Contacts: find person → find email → domain check → draft → rule check → review → Send Ready.
5. Daily at __:__: channel sync → warm routing → email push → LinkedIn push. Log: ____
6. Every 15 minutes: reply watcher → stop other channel → Slack #____ tagging the inbox owner. Log: ____

## Where things are

| Thing | Location / ID |
|---|---|
| Accounts table | |
| Contacts table | |
| Exclusions | |
| Email campaign | |
| LinkedIn campaigns (per persona, per sender) | |
| Slack channel and app | |
| Secrets file | |
| Schedule (cron / launchd / cloud) | |

## Inbox owners (for Slack tags)

| Channel | Account / mailbox | Owner | Slack member ID |
|---|---|---|---|
| LinkedIn | | | |
| Email | | | |

## Adding a source

1. Put new companies into the accounts table with `domain`, `company`, `source`.
2. If the source knows the counts, fill the import columns so paid lookups are skipped.
3. New companies wait at industry approval until a person approves.
4. Expected cost: about ____ per screened company, ____ more per queued company.

## Guards

| Risk | Guard | Where |
|---|---|---|
| Customer / open deal contacted | | |
| Bad copy | | |
| Stale signal | | |
| Same person twice | | |
| Spend runaway | | |

## How to pause

- Email: ____
- LinkedIn: ____
- Schedule: ____

## When something stops

| Symptom | Check | Fix |
|---|---|---|
| No new leads pushed | dry run of the push script: why are rows held? | |
| Many errors in a column | open a failed cell; 429 = rate limit | re-run errored rows |
| No reply alerts | reply watcher log; is the schedule running? is the machine awake? | |
| Credits dropping fast | which column ran; is a gate missing? | pause auto-run |

## Weekly checks

- [ ] Credit balances
- [ ] Rows stalled per step
- [ ] Held drafts and reasons
- [ ] Bounce rate per mailbox
- [ ] LinkedIn senders connected
- [ ] Reply log reviewed
