# 7. Channels and sending

Email and LinkedIn warm people up. In our experience with products over a few thousand dollars a year, meetings came from calls and from replies to very specific messages. Plan the channels as a sequence around the person, not as separate campaigns.

## Email

**Infrastructure**

- Send from secondary domains, never your main domain. Cold email from the main domain puts every employee's mail at risk.
- Warm each mailbox before use. We ran 26 warmed mailboxes at about 15 sends a day each (400 a day total) and capped new leads at 150 a day. That overshoots: with three steps, new leads a day should be at most daily sends ÷ steps (400 ÷ 3 ≈ 130), or follow-ups queue up behind new leads.
- Plain text for the first email. No tracking pixel, no links.
- Stop on reply. Turn "stop for the whole company on reply" on or off deliberately, and write down which.
- Turn on "skip if already in workspace", so a lead from an earlier campaign doesn't get emailed twice.

**Loading leads**

- One always-on campaign per motion, fed by a script that runs on weekdays. The script reads Send Ready rows, applies the last-mile guards ([08](08-always-on-ops.md)), and adds leads with the subject and body as custom variables.
- Before adding new leads, the script removes any not-yet-emailed lead whose row no longer passes (the account became a customer, the draft was held, the signal went stale).

**Every email needs**

- A greeting and signature added by the template, not by the AI. Our signature carried one line of social proof under the sender's title ("Used by <three recognisable customers>").
- An opt-out line: "If this isn't relevant, reply 'no' and I won't follow up."
- Sending hours in the recipient's time zone. A 9am Eastern send lands in the evening in India. Split campaigns by region if your list spans continents.

**Gotchas we hit with Instantly**

- When uploading a CSV, custom columns (the subject and body) default to "Do not import". Left that way, every email goes out blank. Check the mapping, then reload the campaign and confirm the subject and body are still there before launching.
- Bodies must be `<div>` per line, with `<div><br /></div>` for blank lines. The sanitiser dropped bare text between `<br/>` tags.
- API requests need a `User-Agent` header or Cloudflare blocks them.
- Reading reply text needs a separate API scope (`emails:read`). Check your key's scopes on day one.

**Deliverability**

- SPF, DKIM and DMARC set up on every sending domain before warm-up starts.
- Two or three mailboxes per domain, each warmed for two to four weeks before cold sends.
- Bounce rate under 2% per mailbox. Above that, pause the mailbox and check the email source. Treat "catch-all" results from the verifier as risky: send to them only from a separate campaign, or not at all.
- Watch spam complaints and replies like "remove me": add them to the suppression list the same day.

**The legal basics (not legal advice; check your own markets)**

- US (CAN-SPAM): a real physical address in the footer and a working opt-out.
- UK and EU (PECR, GDPR): B2B cold email to work addresses generally relies on legitimate interest. Keep a record of why each person is relevant, honour opt-outs, and say where you got their data if asked. Some countries, Germany in particular, are much stricter; consider leaving them out of cold email.
- Canada (CASL): stricter than the US. Check before including Canadian contacts.
- Keep one suppression list across every tool, and never re-import someone who opted out.
- LinkedIn automation tools are against LinkedIn's terms. Accounts get restricted. Stay well under the tools' daily limits and expect to lose a sender now and then.
- Get a customer's permission before naming them in outreach.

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
