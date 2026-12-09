# 7. Channels and sending

Email and LinkedIn warm people up. For most B2B products over a few thousand dollars a year, the meeting comes from a call or a reply to a very specific message. Plan the channels as a sequence around the person, not as separate campaigns.

## Email

**Infrastructure**

- Send from secondary domains, never your main domain. Cold email from the main domain puts every employee's mail at risk.
- Warm each mailbox before use. We ran 26 warmed mailboxes at about 15 sends a day each (400 a day total) and capped new leads at 150 a day.
- Plain text for the first email. No tracking pixel, no links.
- Stop on reply. Turn "stop for the whole company on reply" on or off deliberately, and write down which.
- Turn on "skip if already in workspace", so a lead from an earlier campaign doesn't get emailed twice.

**Loading leads**

- One always-on campaign per motion, fed by a script that runs on weekdays. The script reads Send Ready rows, applies the last-mile guards ([08](08-always-on-ops.md)), and adds leads with the subject and body as custom variables.
- Before adding new leads, the script removes any not-yet-emailed lead whose row no longer passes (the account became a customer, the draft was held, the signal went stale).

**Gotchas we hit with Instantly**

- Bodies must be `<div>` per line, with `<div><br /></div>` for blank lines. The sanitiser dropped bare text between `<br/>` tags.
- API requests need a `User-Agent` header or Cloudflare blocks them.
- Reading reply text needs a separate API scope (`emails:read`). Check your key's scopes on day one.

## LinkedIn

**Setup (we used HeyReach)**

- One campaign per persona, per sender. Messaging stays consistent and results are comparable.
- Sequence: view profile → connection request with no note (+1 day) → DM1 after accept (+1 day) → DM2 (+3 days) → DM3 (+2 days) → like a recent post → end. Withdraw unaccepted invites after 14 days.
- People who are already connected to the sender skip the invite and get DM1 first.
- With two senders, keep a company with whichever sender got it first, and give new companies to the sender with fewer leads.

**Guards**

- Only contact people on LinkedIn who are also in the email sequence, unless you've decided otherwise. It keeps the story consistent across channels.
- Check every lead against all of the sender's other campaigns, not only the tool's built-in exclusion.
- Watch for sender sessions expiring. When one of our senders' sessions expired, the tool marked both of his campaigns failed. The push script now checks each sender's connection status and routes new leads to a connected sender.
- Check names for stray characters. Two leads had a trailing space in their first name, which shows up in "Hi {first_name}," as "Hi Sam ,".

## Cross-channel stop

A reply on one channel stops the other within 15 minutes:

- Email reply → stop the person in the LinkedIn campaign.
- LinkedIn reply → remove the person from the email campaign and mark them stopped, so the loader never re-adds them.

Match people across channels on the record that holds both the work email and the LinkedIn URL. Log every stop with the reason.

## The calling queue

If you have an SDR, the queue is the main output of the whole system. It rebuilds daily, sorted by score within play.

| Column | Source |
|---|---|
| Account, play, score, tier | Scoring |
| Why now | Strongest signal as a sentence |
| Opening line | Generated from the strongest signal |
| Who to call | Primary contact, title, persona |
| Mobile | Phone waterfall, only for Priority and Hot (phones are expensive) |
| Best time | Contact's time zone |
| Last touched | Most recent activity across all channels |
| Disposition | Not attempted, no answer, gatekeeper, conversation, meeting booked, not a fit |

Track attempts, last disposition, connected yes/no, and objections in the prospect's words.
