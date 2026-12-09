# 5. Personas and contacts

## The title dictionary

Every people search, count and persona match reads from one file: the title dictionary. Ours went through four revisions in the first 100 accounts. Plan for that.

For each persona, write:

- **Include:** titles that count, with seniority prefixes allowed (Head of, VP, Director, Manager, Lead, Senior, Specialist)
- **Exclude:** titles that look similar but aren't
- **Normalisation:** `&` = `and`, `Sr.` = `Senior`, `VP` = `Vice President`, `GTM` = `Go-to-Market`
- **Primary role only:** match the person's main current job. A seller with a side advisory seat titled "Strategy Consultant" should count by their main title

### Rules beat lists

Our first versions excluded non-sales "Enablement" titles one at a time (CX Enablement, Talent Enablement, Brand Enablement). New ones kept showing up. Revision 4 flipped it: a title with "Enablement" counts only if it also contains a sales word (Sales, Revenue, GTM, Field, Partner, Channel, Commercial, Seller). A bare "Enablement Manager" still counts, because at small companies that's sales enablement.

Write your rule first, then test it on the titles from 10 real accounts and read every match.

### Separate counts for related roles

SDRs aren't quota-carrying sellers, but an SDR team with no enablement person was itself a signal for one play. Count related roles separately instead of folding them in.

## Personas and message branches

Map titles to a small number of personas, then personas to message branches. Three branches was enough:

| Branch | Personas | What they care about |
|---|---|---|
| A | Head / VP / Director of the buyer function | Programme quality at scale, proving impact to leadership |
| B | Programme managers, ICs, the first and only hire | Getting admin and busywork off their desk |
| C | Leaders of the team you serve (VP Sales, CRO) | The business metric: ramp time, who's falling behind |

ATL (VP and above, holds budget) and BTL (manager and below, uses the product) is a useful second label for callers.

The persona that converts best isn't always the most senior. Our founders said the programme manager was the title they dealt with most, so branch B was the default opener, not A.

## Who to contact, by segment and play

| Segment / play | Primary | Backup | Escalation |
|---|---|---|---|
| Small, Play 2 | The one person doing the job, any seniority | The function leader, if there is one | Sales leader (has budget, but don't open there) |
| Mid, Play 1 | Programme or onboarding manager (not an individual contributor) | Director / VP of the function (decides) | Sales leader |
| Enterprise | The owner of the specific workflow you automate (e.g. Director of Sales Onboarding) | The programme manager under them | VP of the function. Skip the sales leader |

Two to three contacts per queued account is enough. Cold accounts get the primary only.

## Finding the person and the email

1. **Find the person:** a semantic people search ("Revenue Enablement Manager at Acme (acme.com)") or a people-data API filtered by company and title. Store the LinkedIn URL.
2. **Find the email:** an email finder first, then a waterfall of providers only if the first returned nothing usable.
3. **Check the email domain.** It must match the account's domain or a known alias. People-data sources often return a previous employer's address; we dropped those automatically.
4. **Verify** before loading into a sending tool.

## Guards on contacts

- **One person, one lead.** Dedupe on LinkedIn URL and email across every campaign and both channels.
- **One new contact per company per day.** Five people at one company getting the same email on the same morning get forwarded to each other.
- **Most senior warm contact first** when pacing.
- **At most two warm contacts per company** from engagement sources.
- **Segment-appropriate roles only.** At mid and enterprise accounts we stopped contacting individual-contributor enablers, who can't buy and read outreach as noise.
- **Already worked elsewhere.** Check whether the person is in any other campaign, including older ones the team ran by hand. Our LinkedIn tool's own "exclude contacted" setting let seven people through on day one, so the script checks it too.
