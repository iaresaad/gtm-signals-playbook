# 8. Always-on operations

Once the first batch is approved and sent, the system runs every weekday without anyone touching it. That's only safe with guards at every step and a fast way to hear about replies.

## The daily loop

Weekdays at 08:00, in this order:

1. **Channel sync:** find replies on every channel and stop the person everywhere else.
2. **Warm routing:** pull new engagers from the engagement tool, apply ICP and persona rules, rank them, and send the good ones into the contacts table.
3. **Email push:** reconcile (remove leads that no longer pass), then add new Send Ready contacts that pass every guard.
4. **LinkedIn push:** same, by persona and sender.

Plus, every 15 minutes, all week: **reply watcher** (step 1 only, plus notifications).

One script runs the daily steps in order and logs each with a timestamp. If one step fails, the others still run.

## Guards

| Risk | Guard | Where |
|---|---|---|
| Contacting a customer or open deal | Exclusion check before any spend, then again on account domain and email domain right before sending | Table + push script |
| Bad copy | Rule-check formula, one redraft, AI review, then the push script re-checks greeting, leftover placeholders, one question, subject length, word count | Table + push script |
| Stale signal | Hold any draft whose dated signal is over 120 days old | Push script |
| Wrong-company email | Email domain must match the account or a known alias | Table + push script |
| Same person twice | One lead per LinkedIn URL / email; the sending tool's own workspace dedupe on top | Push script + tool |
| Same company flooded | One new contact per company per day | Push script |
| Worked by the team already | Check every other campaign in the tool, including old manual ones | Push script |
| Disconnected sender | Check sender status; route to a connected sender | Push script |
| Runaway spend | Run conditions on every paid column; check balances before runs; refuse batches over a cap | Table + scripts |
| Overlapping runs | Check for a running copy of the script before starting | Scripts |
| Silent failure | Log every run; alert when a step errors | Scripts |

## Reply handling

Nothing automated writes back to a person who replied. A human takes over every conversation.

The reply watcher:

1. Lists leads with a reply (or an interest status) in the email tool.
2. Lists conversations in each LinkedIn sender's inbox, keeping only messages from the other person after the campaign launch date. (Old connections have years of past DMs; without the date cut they'd all look like replies.)
3. For each new reply: stops the other channel, appends it to a replies log, and posts to Slack.
4. Remembers which replies it has seen, so each one notifies once.

### Slack alerts

Post one message per reply to a channel the whole team watches:

```
@Owner  New reply via HeyReach (LinkedIn) to Owner's LinkedIn
Name: Jane Sample
Title: Director of Sales Enablement
Company: Example Software Inc.
Message:
> Thanks for reaching out, happy to chat next week.
Other channel stopped: email. Take over in HeyReach > Unibox.
```

- **Tag the inbox owner.** LinkedIn conversations record which sender account got the reply; map sender account → Slack member ID. Email replies tag the owner of the mailbox that got the reply.
- **Use the real job title**, not your internal persona label.
- **Include the message text.** It decides whether someone drops everything. For email, the API key needs permission to read email bodies.
- **Slack setup:** create a Slack app with only the incoming-webhook permission, install it to the channel, keep the webhook URL in your secrets file. Owners must be members of the channel for the tag to notify them, including external Slack Connect members.
- **Where it runs matters.** Ours ran on a laptop on a schedule, so alerts paused while it slept. Run it on a server or a scheduled cloud job if replies need same-hour attention.

### When the watcher fails

Ours crashed silently for six days after a LinkedIn campaign was deleted: the API returned "campaign does not exist" and the script stopped. Two replies went unnoticed. Fixes:

- A missing campaign is logged and skipped, never fatal.
- A "stop" that fails because the lead or campaign is gone is logged as a no-op, so it doesn't retry every 15 minutes.
- Check the watcher's log weekly, or have it post a daily "still running, N replies today" heartbeat.

## Weekly checks (15 minutes)

- Credit balances on every paid tool
- Rows stalled at each step (counts by status)
- Held drafts and why
- Bounce rate per mailbox
- Sender connection status on LinkedIn
- The reply log: anything not picked up?
- The runbook: does it still match reality?

Keep a runbook (template: [`templates/runbook.md`](../templates/runbook.md)) with how a row flows, how to add a source, what each guard does, how to pause sending, and what to check when something stops.
