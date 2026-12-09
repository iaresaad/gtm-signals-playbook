# 8. Always-on operations

Once the first batch is approved and sent, the system runs every weekday without anyone touching it.

This repo ships the scorer and the copy checker. The push scripts, reconcile step, reply watcher and Slack alerts described here were written for our own stack and aren't included; this chapter is their spec. An AI coding assistant can build them from it against your tools' APIs (see [AGENTS.md](../AGENTS.md)). That's only safe with guards at every step and a fast way to hear about replies.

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

## After a reply

1. **Classify** within the hour: interested, referral (they named someone else), not now, not interested, out of office, unsubscribe. Unsubscribes go on the suppression list immediately.
2. **Book.** For interested replies, offer two times or a booking link in the first answer. Speed matters more than polish.
3. **Hand off.** Agree in advance who takes the meeting (founder, AE) and what the brief contains: the opening line, caller context, the thread, and the account's tier and play.
4. **Log it** wherever the team keeps pipeline, with the source, play, persona, strongest signal and score version from the lead. Without that, chapter 10's "meetings by signal" can't be answered.
5. **Referrals** become new contacts at the same account, with the referrer's name as the opening fact (with permission).

## Re-contact and decay

- **Cooldown.** A person who finished a sequence without replying isn't contacted again for 90 days, and only with a new dated signal. A "not now" gets a reminder at the time they named. A "no" or an unsubscribe is permanent.
- **New signal on a worked account.** Re-score it. If it moved up a tier, contact a different persona first, opening with the new fact.
- **Monitor accounts** stay in the universe and are re-checked each weekly run; they move up when something fires.
- **Re-score weekly.** Signals expire; an account's tier should fall when its facts get old.

## Weekly checks (15 minutes)

- Credit balances on every paid tool
- Rows stalled at each step (counts by status)
- Held drafts and why
- Bounce rate per mailbox (pause any above 2%)
- Sender connection status on LinkedIn
- The reply log: anything not picked up?
- The runbook: does it still match reality?

Keep a runbook (template: [`templates/runbook.md`](../templates/runbook.md)) with how a row flows, how to add a source, what each guard does, how to pause sending, and what to check when something stops.
