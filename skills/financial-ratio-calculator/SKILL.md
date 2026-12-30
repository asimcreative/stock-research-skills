---
name: financial-ratio-calculator
description: Calculates financial ratios from a company's statements, including ROE, ROIC, ROA, gross, operating and net margin, asset turnover, interest cover and debt ratios, with each formula written out, trailing twelve month figures built correctly, average balances where they belong, and the cases where a ratio stops meaning anything. Use when someone asks "calculate ROE", "how to calculate ROIC", "work out the financial ratios", "DuPont analysis" or "is this return on capital good".
license: MIT
---

# Financial Ratio Calculator: ROE, ROIC, Margins and Interest Cover

Ratios make companies of different sizes comparable, but only when they are computed the same way. Two websites can show two different ROE figures for the same company because one used year-end equity and the other used the average, or one used adjusted profit. This skill computes ratios from the filings with each formula shown, so the user can check every step and compare like with like.

## Inputs and conventions to agree first

- Source statements and the periods. Prefer the filings over a data site.
- Which profit figure: statutory or the company's adjusted one. Default to statutory and show adjusted alongside if the user wants it.
- Period basis: last full year, or trailing twelve months (TTM).
- Balance sheet basis: average of opening and closing balances for return and turnover ratios, closing balances for point-in-time ratios such as debt to equity.
- Tax rate for ROIC: the effective rate from the tax note, or a rate the user chooses. Say which.

## Trailing twelve months

```text
TTM = last full year + current year to date - same period of last year to date
```

Or add the last four quarters when quarters are reported separately. Do not add four quarters if some are reported only as year-to-date figures; subtract first. Balance sheet items are never summed; use the latest balance, or an average of balances.

## Ratio sheet

| Ratio | Formula | Note |
| --- | --- | --- |
| Gross margin | gross profit / revenue | Only when costs are shown by function |
| Operating margin | operating profit / revenue | Check what the company includes in operating profit |
| Net margin | profit to shareholders / revenue | Exclude minority interests |
| Asset turnover | revenue / average total assets | Low for utilities, high for retailers |
| ROA | profit to shareholders / average total assets | Useful for banks with care |
| ROE | profit to shareholders / average shareholders' equity | Inflated by debt and by buybacks that shrink equity |
| ROIC | NOPAT / average invested capital | See below |
| Interest cover | operating profit / interest expense | Lease interest included if leases are counted as debt |
| Debt to equity | total borrowings / shareholders' equity | Add lease liabilities consistently or not at all |
| Net debt to EBITDA | net debt / EBITDA | Match the lease treatment on both sides |

## ROIC, step by step

```text
NOPAT            = operating profit x (1 - tax rate)
invested capital = shareholders' equity + minority interests + borrowings
                   + lease liabilities - cash not needed for operations
ROIC             = NOPAT / average invested capital
```

Hypothetical example. Operating profit 150, tax rate 25%, so NOPAT is 112.5. Invested capital was 900 at the start of the year and 1,000 at the end, average 950. ROIC is 112.5 / 950 = 11.8%. If the same company earned 112.5 on average invested capital of 1,500 three years ago, the return has improved, and the next question is whether it came from better margins or from using less capital per unit of sales.

Some analysts remove goodwill from invested capital to see returns on the operating assets, and keep it in to see returns on what was actually paid. Both are useful. Say which one is shown.

## Splitting ROE

ROE can be split into three drivers, which shows whether a high figure comes from the business or from debt:

```text
ROE = net margin x asset turnover x (average assets / average equity)
```

Hypothetical: margin 8%, turnover 1.2, assets to equity 2.5. ROE = 0.08 x 1.2 x 2.5 = 24%. A peer with the same turnover of 1.2 reaches the same 24% from a margin of 4% and assets to equity of 5 (0.04 x 1.2 x 5 = 24%). It relies on twice as much balance sheet gearing for the same return, so a fall in margin hurts it far more.

## When a ratio stops meaning anything

- Negative or tiny equity makes ROE and debt to equity meaningless or absurdly large. Say so instead of printing a number.
- Negative earnings make P/E and interest cover meaningless. Use revenue or cash measures instead and explain.
- Banks and insurers: gross margin, EBITDA and net debt do not apply. Their own measures (such as capital ratios set by regulators) need a different skill and the regulator's definitions.
- One-off gains or write-downs distort a single year. Show the ratio with and without them.
- A recent large acquisition makes average balances misleading because the bought business was only owned for part of the year.

## Present it

A table with each ratio by year, the formula used, and the source line. Add a column with the peer median only if the peers were computed with the same formulas. Under the table, one or two sentences on the trend. Ratios describe the past. Remind the user that they do not on their own say whether the shares are cheap or a good buy, and that personal investment advice should come from someone licensed to give it.
