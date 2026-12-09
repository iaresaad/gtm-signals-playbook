# 11. Lessons learned

Each of these happened in production. Most cost a day or more to find.

## Data and scoring

| What happened | Fix |
|---|---|
| Company size was in both the filters and the score, so large companies always ranked first | Shape goes in filters, never points |
| One job post fired three hiring signals and pushed a quiet account to Hot | Caps per signal group |
| Half the points came from signals with no data source yet, so every score was compressed | Score only live signals; park the rest at 0 |
| "Acquisition" scored the same for buyer and target | Score the acquirer; flag the target as a buying freeze |
| A jewellery brand's seasonal collections counted as "product launches" | Gate launch pace on industry; write down what isn't a launch |
| Title exclusions kept missing new non-sales "Enablement" titles | Require a sales word instead of excluding others one by one |
| People-data returned sellers whose side gig matched the title filter | Match the primary current role only |
| An empty cell passed a numeric test (`"" >= 0` is true in JavaScript) | Check `Number.isFinite` in every numeric test |
| A missing count divided by itself gave Infinity and triggered a paid lookup | Gate paid steps on the inputs being finite numbers |

## Exclusions and duplicates

| What happened | Fix |
|---|---|
| A customer came in under its `.co` domain and passed the `.com` exclusion | Also hold same-brand, other-TLD matches |
| People-data returned a contact's previous employer's email | Email domain must match the account |
| The LinkedIn tool's "exclude already contacted" let 7 people through on day one | Check every campaign via the API before adding |
| A webhook mapped onto the account table's domain column overwrote the domain on every existing row | Never map a webhook onto a key column; land events in their own table and look them up |

## Copy

| What happened | Fix |
|---|---|
| Every contact at an account got the same fact and pain line | Draft per person, by persona branch |
| Drafts said a role "is open" after it was filled | Banned; the rule check catches "open" in every form |
| Drafts stated the prospect's team size back to them | Keep counts out of the brief entirely |
| A draft referenced a June job post in December | Hold drafts with signals over 120 days old |
| The same "worth a quick chat?" ask went to everyone | Ask styles rotated per contact |
| An email tool's sanitiser silently dropped lines | `<div>` per line; send a test to yourself after any template change |

## Operations

| What happened | Fix |
|---|---|
| Two screening runs overlapped and drained the data balance | Check for running copies and balances before every run |
| The scheduled job never ran: macOS blocks background jobs from reading `~/Desktop` | Keep the repo outside Desktop, Documents and Downloads, or run it on a server |
| A daily script crashed 3 days in 5 on network timeouts while paging a large table | Retry network errors and rate limits with backoff |
| A LinkedIn sender's session expired; the tool failed his campaigns; they were later deleted, and the reply watcher crashed on the missing campaigns for six days | Skip missing campaigns, route around disconnected senders, heartbeat alerts |
| Leads in failed campaigns sat unsent and nobody noticed | Check sender status before routing; report leads per campaign weekly |
| The API key for the email tool couldn't read reply text | Check key scopes on day one |

## Process

- **Write decisions down the day they're made**, with who decided. Three weeks later nobody remembers why the ceiling is 1,000.
- **Mark provisional numbers as provisional**, and list what would make them final.
- **Approve the first batch of every new campaign by reading it**, in the rendered form the recipient will see.
- **Run a 5-row test before every bulk run** and compare the output with values you know.
- **Review the build with fresh eyes.** Three separate reviews (spec defects, cost, copy) at the end of the first build found 19 spec defects, a 70% cost cut and the reasons the copy read flat.
