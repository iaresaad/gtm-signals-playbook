# Glossary

| Term | Meaning here |
|---|---|
| **Account** | A company, identified by its main web domain |
| **Action run** | Clay's billing unit: one column computing one cell |
| **ATL / BTL** | Above the line (VP and up, holds budget) / below the line (manager and down, uses the product) |
| **Auto-run** | A table setting that computes new rows as they arrive. Off until a person approves a run |
| **Brief** | The facts an AI writer is allowed to use for one contact. Nothing outside it can appear in the email |
| **Buyer function** | The team that buys your product (e.g. sales enablement, security, data engineering) |
| **Caller context** | Every fired signal as a sentence, for whoever calls. Includes facts never said in copy |
| **Cap / cap group** | A maximum on the points a group of related signals can add, so one fact can't count several times |
| **Cold signal** | Evidence the company has the problem (a job post, an acquisition), whether or not they're looking |
| **Combined cap** | A cap across two groups that measure the same pressure (e.g. ratio and hiring) |
| **Copy-safe** | A signal that can be said to the prospect. Website visits, internal reviews, ratios and incidents aren't |
| **Credit** | A data vendor's billing unit. Its dollar price depends on your plan |
| **Custom variable** | A per-lead field in the sending tool (e.g. the drafted subject and body) that the template inserts |
| **De-anonymisation** | Matching a website visit to the company (sometimes the person) behind it |
| **Effective tier** | The static tier after signals have raised it. Signals never lower it |
| **Elevation reason** | The signals that raised an account's tier. What the rep leads with |
| **Enabler** | In the first example, a person in sales enablement (the buyer function) |
| **Exclusion** | A company you must never contact: customer, open deal, competitor, partner, do-not-contact |
| **Fail fast** | Run the cheapest check first and stop at the first failure, so later paid checks never run |
| **Filter** | A rule with no points that decides the play, segment or pitch |
| **Floor** | Pass/fail rules for "could this company ever buy?" Failing means "Below floor": not scored and not contacted. Separate from **Excluded** (customers, open deals, competitors), which is checked first |
| **Gate / run condition** | The condition that must be true before a paid step runs on a row |
| **Industry approval** | A person's yes/no on industry fit, after an AI proposal, before money is spent on the account |
| **Opening line** | The strongest copy-safe, dated signal as a sentence. The first line of the email |
| **Persona / branch** | A group of titles that care about the same thing (persona), mapped to a message variant (branch A, B, C) |
| **Play** | A pain plus an offer plus the signals that spot it. Each account gets one |
| **Priority tier** | Accounts a person marked "work first". Above Hot |
| **Proof** | An approved customer result, used word for word |
| **Queued** | Passed exclusions, approval and floor; ready for contacts and outreach |
| **Ramp** | The time a new seller takes to reach full productivity |
| **Reconcile** | Before adding new leads, removing not-yet-sent leads whose rows no longer pass |
| **Rollup** | An account field computed from the people beneath it (e.g. people following you). Never written directly |
| **Sales assist** | Reaching out to product users to learn the pain and get introduced to the budget holder |
| **Score version** | A label stamped on every score so you know which weights produced it |
| **Segment** | A size or maturity group that changes who you contact and how you frame value (small, mid, enterprise) |
| **Send Ready** | A contact whose draft passed the rule check and the review, with a verified email on the account's domain |
| **Served team** | The team your product serves or scales with (e.g. sellers, engineers) |
| **Signal register** | One row per signal: source, refresh, storage, update rule, expiry, action, health check |
| **Signal** | Dated evidence of pain or intent that earns points |
| **Static tier** | An account tier set from fit and strategic value before any signals (Tier 1, 2, 3) |
| **Strongest signal** | The highest-point signal that fired |
| **Suppression list** | Everyone who must never be emailed again (opt-outs, bounces, complaints), shared across tools |
| **Tier** | Priority, Hot, Warm, Cold, Monitor. Decides the action |
| **Unibox** | HeyReach's shared inbox for all LinkedIn senders |
| **Update rule** | How a field changes when new data arrives: overwrite, set once, append, rolling count, best seen, rollup |
| **Warm signal** | A person engaging with your category or with you (visit, post reaction, sign-up) |
| **Warm-up** | Sending low volumes between mailboxes for weeks so a new mailbox builds a sending reputation |
| **Waterfall** | Trying data providers one after another until one returns a value, paying only for the first hit |
| **Window** | How long a signal stays valid after its date |
| **Booking credit** | Credit for booking the meeting. Separate from origination |
| **Chase ladder** | The escalating reminders when a lead sits unworked (2, 3 and 6 days in our build) |
| **Deal source** | The channel used to book the meeting. Never used to size the engine |
| **Engine** | Every lead source and every channel that works leads, measured in one funnel |
| **Lead** | One person at one company with one reason to contact them. Lives in its own pipeline |
| **Lead source** | The signal that created the lead, set by the system |
| **Origination** | Credit for creating the lead, wherever it was booked |
| **Pure cold** | No signal on the contact and no earlier deal on the account |
| **Recycle** | A lost deal put back into the lead pipeline to be worked again |
| **Signal stacking** | Counting distinct signals per account across all sources to rank who to work next |
| **SQL** | A held meeting whose deal is still open, or was lost after the first meeting. Define your own in `templates/definitions.md` |
| **Unworked** | No logged call, email or LinkedIn touch since the lead was created |
