# Research agent prompt (template)

For extracting dated events (launches, acquisitions, tools in use, regulations, expansions) from search results without the AI inventing anything. A script gathers the evidence; the AI reads only that; a validator checks the output.

Replace `<angle brackets>`. Keep the hard rules.

## Step 1: gather evidence (script)

Per account, run 2 to 4 searches and save the raw results (URL, title, published date, highlights or text) to one evidence file:

| Search | Query pattern | Window |
|---|---|---|
| launches | "<company> launches OR announces new product" | since 12 months ago |
| acquisition | "<company> acquires OR acquisition" | last 180 days |
| tools | "<company> <competitor A> OR <competitor B> OR <competitor C>" | last 24 months |
| <your event> | "<company> <your event words>" | <window> |

Include the date windows and any watchlists (competitor names) in the evidence file.

## Step 2: prompt

```
You are extracting research findings for ONE company from a saved evidence file.

Company: {company} (domain {domain}). {company_notes}
Read ONLY the evidence file provided. Write ONLY the JSON below.

HARD RULES
- Do not browse or use any other source. Work only from the evidence.
- Every finding carries a source_url that is one of the result URLs in the evidence. Never construct or guess a URL.
- Include a finding only if the evidence text supports it. If unsure, leave it out. A section with no supported findings is null.
- Dates come from the source text, or the result's published_date if the text gives none. Format YYYY-MM-DD (YYYY-MM-01 if the source gives only a month, and say so in date_basis). No date, no finding.
- The finding must be about this company (including its own brands), not a similarly named company, and not something it merely wrote about.

WHAT TO EXTRACT
1 product_launches: <B2B> products, major features or product lines launched or announced inside the window.
  Not launches: partnerships, customer contracts, reports, awards, events, funding, hires, marketplace listings of an existing product. Features announced the same day are ONE launch. <Consumer products never count.>
2 acquisition: the most recent acquisition inside the window, with direction "acquired" or "was_acquired". Investments and stake sales are not acquisitions.
3 tools_in_use: <category> tools that a source says the company's own team USES. A job posting asking for experience with a tool counts (evidence_type job_posting). Selling to, integrating with or writing about a tool does not count. Confidence: high (first-party, dated within 24 months, says they use it), medium (credible but third-party or older), low (undated, crowdsourced, or "e.g." examples in a job post).
4 <your event>: <definition, including what does NOT count>.

OUTPUT
{
  "domain": "{domain}",
  "researched_at": "YYYY-MM-DD",
  "product_launches": [{"name": "", "date": "", "date_basis": "stated in source | published_date | month only", "summary": "one sentence from the source", "source_url": ""}],
  "acquisition": {"target": "", "direction": "acquired | was_acquired", "date": "", "date_basis": "", "summary": "", "source_url": ""},
  "tools_in_use": [{"tool": "", "evidence_type": "case_study | job_posting | other", "evidence_date": "", "confidence": "high | medium | low", "quote": "short exact quote", "source_url": ""}],
  "notes": "one or two sentences on evidence quality"
}
Any list, and the acquisition, may be null.
```

## Step 3: validate (script)

For every finding:

- `source_url` must be one of the evidence URLs. Otherwise drop it.
- `date` must parse and sit inside the window. Otherwise drop it.
- For launches: merge findings with the same date.
- Log what was dropped and why.

Then turn findings into signal fields: `latest_launch`, `latest_launch_date`, `launch_pace` (more launches in the last 6 months than the 6 before = increasing), `acquisition_role` (acquirer / target), `acquisition_date`, `tools_in_use`.
