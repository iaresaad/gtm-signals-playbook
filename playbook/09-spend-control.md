# 9. Spend control

The fastest way to lose a month's data budget is one table on auto-run with a missing gate. We lost a balance to zero once, because two screening runs overlapped (one left running from an earlier session).

## Know the unit costs

Before building, read each vendor's pricing page and write down the cost of every call you'll make. Ours, as an example of the shape (check current prices):

| Step | Unit cost |
|---|---|
| Semantic company search, 100 results | about $0.10 |
| Semantic people search, 10 results | about $0.007 |
| Buyer-function people count | about 0.2 credits |
| Served-team people count | about 0.5 credits |
| Company profile | 0.3 to 0.7 credits, depending on fields requested |
| Job posting pull | about 0.03 credits per posting |
| AI column run | a few cents with your own model key |
| Email finder lookup | about 1 token per found email |

A credit is the vendor's own unit, and its dollar price depends on the plan. Get the price per credit (and per action run, per lookup) in writing before you build, and turn every estimate below into dollars.

## Cost per queued account

Add up the steps a typical queued account goes through. Our first design cost about 1.4 people-data credits per queued account. An audit cut it to about 0.4 (minus 70%) with four changes:

1. **Drop fields nothing reads.** An SDR count fed nothing in the score or messaging. Gone.
2. **Use free data from discovery.** Headcount and latest funding came free with the semantic search results for 59% of companies. The paid profile ran only when they were missing.
3. **Pull instead of watch.** A weekly job-posting search with a 7-day window replaced a continuous watcher: about 2 credits a week against about 37.
4. **Contact fewer people at cold accounts.** Primary contact only.

Do this audit once the first version works. Ask, for every paid column: what reads this, and is there a free source for it?

## Gates

- Every paid column has a run condition. The base gate is "industry approved AND not excluded".
- Each count runs only if the previous one passed.
- Keep existing results: a re-run never re-buys a value that's already there.
- Freeze request bodies in version control. A changed field list can add a premium field to every row.
- Alert if the cost per candidate row goes above a threshold (we used 0.3 credits, against about 0.25 expected).

## Weekly budget

Set a cap per tool per week, and have scripts print the projected cost and stop for confirmation above it.

Example for 250 queued accounts a week:

| Tool | Weekly estimate | Cap |
|---|---|---|
| People-data API | about 110 credits | 150 |
| Semantic search | about $25 | $30 |
| Email finder | about 360 lookups | plan limit |
| Clay | about 5,500 action runs | plan limit |

## Before every run

1. Check balances (most people-data APIs have a free balance endpoint).
2. Check nothing else is already running.
3. Run the free count or a dry run first and read the projected cost.
4. After the run, record credits used next to what it produced.
