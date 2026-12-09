# 1. ICP, pain and plays

Signals only work if you know what problem they're evidence of. This chapter turns "who buys and why" into three things the system can use: a floor, segments, and plays.

Fill in [`templates/company-profile.md`](../templates/company-profile.md) as you go.

## Step 1: write the pain as work, not as a category

Bad: "Companies struggle with sales enablement."
Good: "Every new AE takes five months to close a first deal, and the one enablement manager spends two days a week scheduling sessions and chasing quiz completions."

The good version tells you three things the bad one doesn't:

- **Who feels it:** the enablement manager (does the work) and the sales leader (pays for the slow ramp).
- **What makes it worse:** more new hires, more products to learn, fewer enablement people per seller.
- **What you can observe from outside:** hiring sales reps, product launches, acquisitions, job posts for enablement roles.

That last list is where your signals come from. If the pain can't get worse in a way someone outside the company could see, signals won't work well for this product, and you should lean on warm sources (website visitors, people engaging with your content) instead.

Get the pain from recorded sales calls and closed-won notes, not from the website. Write down the customer's words.

## Step 2: find the floor

The floor answers "could this company buy at all?" It should be one to four checks you can verify with data.

Ask: what must exist at a company for the product to make sense?

| Product sells to | Floor might be |
|---|---|
| Sales enablement teams | At least 1 enablement person, 20 to 1,000 sellers, under 20,000 employees, B2B software |
| Security / compliance teams | At least 1 security person, sells to regulated industries or enterprise, 100+ employees |
| Data / analytics engineers | At least 3 data engineers, uses a cloud warehouse |
| Finance teams at multi-entity companies | 2+ legal entities, a finance team of 5+ |

Set the numbers from your customers, not from round numbers. Take your 10 to 20 best customers, measure each floor field for them, and set the floor just below the smallest. Our upper limits (1,000 sellers, 20,000 employees) came from the ICP description and were marked provisional until checked against the customer list. Mark yours the same way.

**Industry fit is a judgement, so a person makes it.** A numeric floor lets through companies whose "sellers" are retail floor staff or insurance agents. We had an AI propose fit with a written reason and a person approve it before anything was spent. Record every decision with its reason, so the next run doesn't ask again.

## Step 3: segments

Segments group accounts that buy differently. Usually two or three, split by size or maturity:

| Segment | What's different |
|---|---|
| Small (first platform) | 1 to 3 people in the buyer function. No incumbent tool. The doer is the buyer |
| Mid (replace incumbents) | A lean team stretched across many sellers. Has point tools. A director decides |
| Enterprise (point solution) | Layers of management. Won't replace their stack. Buys one thing alongside it |

Segments change who you contact (see [05-personas-contacts](05-personas-contacts.md)) and how you frame the value. They don't change the score.

## Step 4: plays

A play is a pain plus an offer plus a way to spot it. You want two, maybe three. More than that and the messaging stops being specific.

Write each one like this:

| | Play 1 | Play 2 |
|---|---|---|
| Who | Established team, company growing fast | Team of one or two, company growing |
| Filter match | Team size 4+ AND hiring pace aggressive | Team size 1 to 3, any hiring pace |
| The problem | Each unramped new hire costs money, and the cost scales with hiring | One or two people can't run five tools and still do the job |
| The offer | Automate onboarding, show where ramp breaks | One platform to start with and grow into |
| Strongest signals | Aggressive hiring, acquisition, product launch, new sales leader | First hire in the function, an exec hired, open role in the function |
| Who to contact first | Programme manager, then director | The one person doing the job, then the sales leader |
| Proof to lead with | Customer stories about ramp at volume | Customer stories about getting started fast |

**When an account matches both, pick one by rule.** We picked the play with the budget conversation (ramp cost) over the category conversation (first platform). Store it in one field, `play_assigned`, that messaging and the queue both read.

**Sort within a play, never across plays.** A caller who switches play every third dial does neither well. Block calling time by play.

## Step 5: exclusions

Before any spend, every account is checked against:

- Current customers
- Open deals (pull these from your CRM weekly)
- Competitors, and companies that sell something adjacent (they'll read your outreach as intel)
- Partners and investors
- A do-not-contact list

Match on domain, and also on brand name with other domains. We missed a customer because the data source had their `.co` domain and the CRM had `.com`. The check now also holds same-brand-other-TLD matches.

## Output of this chapter

- A one-paragraph pain statement in the customer's words
- Floor rules with numbers, each marked "calibrated" or "provisional"
- Two or three segments
- Two or three plays in the table format above
- An exclusion list
