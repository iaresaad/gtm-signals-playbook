# 10. Measurement and how the score evolves

The first weights are guesses. Replies and meetings tell you which guesses were wrong.

## Funnel metrics, weekly

| Stage | Metric | Our numbers, for reference |
|---|---|---|
| Sourcing | Candidates added, by source | |
| Screening | Pass rate through the floor | about 60% of screened companies queued |
| Contacts | Send-ready contacts per queued account | about 1.2 to 1.7 |
| Copy | Drafts held by checks or review, and why | |
| Email | Sent, bounced, replied, positive | |
| LinkedIn | Invites, accepted, replied | |
| Meetings | Booked, by source, signal and persona | |

The honest state of our numbers: the system had been running about three weeks when this was written, with a few hundred people contacted. Replies so far were a handful (one interested, one referral to the right person, one engaged conversation, one no, several auto-replies), and too early for meeting rates. Treat the method as tested for mechanics and cost, not yet for conversion. Fill in your own column and judge from that.

## Learning tables

Every sent message carries what produced it: source, play, segment, persona branch, strongest signal, ask style, prompt version, score version. Then you can answer:

- **Reply rate by strongest signal.** Which signals start conversations? Raise their points. At typical reply rates of 1 to 5%, a few hundred sends per signal is the minimum before cutting one; zero replies in 100 sends happens by chance often enough to mislead.
- **Meetings by tier.** If Warm books as many meetings as Hot, the tiers aren't separating.
- **Reply rate by persona branch and ask style.** Which openers and asks work for whom.
- **Pass rate by source.** Which sources are worth the screening cost.

Wait for volume before acting. Telling a 3% reply rate from a 5% one takes about 1,000 sends per group. Below that, trust large gaps only (one signal at 8%, another at 1%), and lean on what the replies say.

## Calibrate thresholds from customers

For open thresholds (what counts as "aggressive hiring"? what team size splits small from mid?), measure your 10 to 20 best customers and 50 lookalikes on the same fields. For a band that separates segments, the median of your customers is a defensible split. For a floor, go just below the smallest customer ([01](01-icp-pain-plays.md)); the median would exclude half of them. A round number is a guess either way.

## Evolving the model

1. Change one thing at a time: a weight, a threshold, a new signal.
2. Bump `score_version` / the prompt version.
3. Re-score and look at which accounts changed tier. Ask someone who knows them whether the moves make sense.
4. Compare the next few weeks of replies by version.

New signals start at zero points (`parked`) while you check their coverage. Before paying for a data source, test it on 10 accounts you know: does it return data for them, and is the data right?

## What a review cycle looks like

Every two to four weeks, an hour with the people who take the calls:

- Read 20 sent emails and 10 replies together.
- Look at the reply-rate tables.
- Decide one or two changes, write them in the decision log ([`templates/decision-log.md`](../templates/decision-log.md)), with who decided and why.
