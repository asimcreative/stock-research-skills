---
name: financial-data-source-check
description: Verifies figures from stock data websites, screeners and summaries against the company's own filings, finds mismatches caused by adjusted versus statutory profit, trailing periods, currency, units, share counts and stale data, and keeps a source log for every number. Use when someone asks "why do two sites show a different P/E", "are these stock numbers right", "where do I find a company's official filings", "check this against the annual report", or pastes figures from a screener.
license: MIT
---

# Check Stock Data Against the Company's Filings

Data websites and screeners are fast, and they disagree with each other more often than people expect. They choose their own definitions, update at different times, and sometimes make plain errors. Research that rests on their figures inherits those choices without knowing it. This skill traces each number the user relies on back to a primary source, explains any difference, and leaves a record of where every figure came from.

## Rank the sources

1. **Primary:** the company's filings with the regulator or exchange (annual and interim reports, yearly and quarterly filings) and its formal announcements.
2. **Company secondary:** results presentations, investor relations pages and fact sheets. Useful, but not audited, and they lead with the figures the company prefers.
3. **Third-party:** data sites, screeners, broker summaries, news articles, aggregated estimates. Good for finding candidates and spotting questions. Not good enough for conclusions without a check.

Where to find primary filings depends on the country. In the US, filings are on the regulator's public system. Many other countries have a national filing system or require filings on the exchange's website. Ask where the company is listed and look up the official place; do not guess a web address.

## What to check for each figure

For every number the user plans to use:

- **Definition.** Which profit? Statutory net profit to shareholders, or an adjusted figure? Which EBITDA? With or without lease effects, with or without share-based pay?
- **Period.** Last fiscal year, calendar year, trailing twelve months, or a forecast? When was it last updated?
- **Shares.** Basic or diluted, weighted average or latest count? This changes EPS and market value.
- **Currency and units.** A company listed in one country may report in another currency. Thousands against millions is a frequent error.
- **Restatements.** A data site may still show figures the company later restated.
- **Corporate actions.** Share splits, consolidations and spin-offs can leave per-share history broken or misaligned on some sites.
- **Forecasts.** Estimates are opinions from analysts, and the set of analysts included varies by provider. Treat them as estimates, give the source and date, and never present them as reported figures.

## Process

1. List the figures the analysis depends on. Usually ten to twenty.
2. For each, record the third-party value, its source and the date viewed.
3. Find the same item in the primary filing. Record value, document, page or note number.
4. If they match, mark it. If not, find the cause from the list above.
5. Decide which value to use, normally the primary one, and say so.

Hypothetical row: "P/E | site A 12.1, site B 15.8 | site A uses adjusted EPS of 2.48, site B uses statutory diluted EPS of 1.90 at a price of 30.00 | statutory 30.00 / 1.90 = 15.8 | use 15.8 and show adjusted separately".

## Source log

Keep this log with the research so anyone can check it:

```text
Figure | Value used | Definition | Period | Source (document, page/note) | Date checked | Third-party value and difference
```

## Common reasons for a mismatch

- Adjusted against statutory earnings.
- Trailing twelve months against last fiscal year.
- Basic against diluted shares.
- Enterprise value built with or without leases, minority interests or cash.
- Dividends per share including or excluding a special dividend.
- Currency conversion at a different rate or date.
- Stale data after a restatement or a share split.
- Market value built from one share class only, when the company has two or more classes or listings.
- Enterprise value mixing today's share price with net debt from a balance sheet that is many months old.

## Hand-over

Return the checked figures, the source log and a list of anything that could not be verified from a primary source, clearly marked. Do not fill gaps with figures from memory. Where no primary source exists for a figure, say so and suggest the user treat it with caution or leave it out of the conclusion.
