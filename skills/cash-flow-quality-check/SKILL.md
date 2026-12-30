---
name: cash-flow-quality-check
description: Tests whether reported profit turns into cash by comparing operating cash flow with net profit, explaining working capital moves, separating maintenance from growth capex, and calculating free cash flow under one stated definition that treats leases, share-based pay and interest consistently. Use when someone asks "how do I calculate free cash flow", "is the profit real", "why is cash flow lower than earnings", "cash conversion" or "analyse the cash flow statement".
license: MIT
---

# Cash Flow Analysis and Free Cash Flow Calculation

Profit depends on accounting choices about timing. Cash in the bank does not. Over several years, a healthy company turns most of its profit into operating cash. When it persistently does not, something in the earnings deserves a closer look. This skill compares the two, finds the gap, and computes free cash flow under a definition written down for the user. It describes the cash picture and leaves any investment decision with the user.

## Material needed

- Cash flow statements for five years if available, plus income statements and balance sheets for the same years.
- Notes on property and equipment, intangibles (especially capitalised development or software costs), leases, share-based payments, and acquisitions.
- The accounting standard and the year. IFRS reporters have long been allowed to choose where interest paid appears (operating or financing), while US GAAP puts it in operating cash flow. IFRS 18, which applies to annual periods starting on or after 1 January 2027 (earlier adoption is allowed), removes most of that choice for companies whose main business is not lending or investing. Check which standard the company applied in each year, because the change can break a multi-year comparison. Read the cash flow policy note to see where this company puts interest, because it changes comparisons between companies.

## Step one: conversion

```text
cash conversion = cash from operations / net profit
```

Look at the multi-year total, not one year. A single weak year can be timing. Years of conversion well below 1 while profit grows is the pattern to explain. For capital-heavy firms, depreciation makes operating cash higher than profit in normal times, so compare with the company's own history and peers.

## Step two: explain the gap

Walk down the reconciliation at the top of the cash flow statement (or the note that holds it):

- **Non-cash charges added back**: depreciation, amortisation, impairment, share-based pay. Large and rising share-based pay is a real cost to owners even though no cash leaves; it is paid in shares instead.
- **Working capital**: receivables, inventory, payables. A rise in receivables or inventory uses cash. Check whether it matches growth or runs ahead of it.
- **Non-cash gains removed**: profit on asset sales, fair value gains. These raise profit without cash.
- **Provisions**: building up provisions lowers profit before the cash goes; releasing them raises profit with no cash coming in.

Hypothetical example: net profit 100, operating cash flow 60. The reconciliation shows receivables up 50 and inventory up 30 against revenue growth of 5%. The profit was booked, but most of the cash has not arrived. That is the first question for the next earnings call or the next report.

## Step three: what the business must spend

- **Capital expenditure** from the investing section, including purchases of intangibles and capitalised development costs. Leaving those out flatters free cash flow.
- **Maintenance versus growth.** Companies rarely split these. Depreciation is a rough floor for maintenance needs in a steady business, and it can be too low when prices of equipment have risen. If the company gives its own split, quote it and name the source.
- **Acquisitions.** A company that buys growth every year has a recurring use of cash even if it sits below free cash flow in its own presentation.

## Step four: free cash flow, defined

There is no single official definition. Pick one, write it down, and use it for every year and every company compared.

```text
free cash flow (to equity, simple) = cash from operations
                                   - capital expenditure (tangible and intangible)
                                   - lease principal payments (IFRS reporters)
                                   - interest paid, if it sits in financing
```

Lease principal payments sit in financing under IFRS 16, which makes operating cash flow look higher than it did before that standard. Subtract them so a company that leases its shops is comparable with one that owns them.

Continuing the example: operating cash 60, capex 80, lease principal 25. Free cash flow is 60 - 80 - 25 = -45. Profit of 100 sits beside cash burn of 45. Now ask how that gap was funded: new debt, new shares, or cash on hand.

## Warning patterns

- Operating cash propped up by selling receivables (factoring) or by stretching suppliers through supplier finance programmes. Look for these terms in the notes and policies.
- Rising capitalised costs, so expenses move from the income statement to the investing section.
- Big swings at year end, such as payables jumping in the last month. Interim cash flows help show whether this is seasonal.
- Dividends or buybacks larger than free cash flow for several years, paid for with borrowing.
- Interim cash flow statements presented year to date. To get a single quarter, subtract the prior year-to-date figure.

## Summary to give the user

A five-year table: net profit, operating cash flow, conversion, capex, lease payments, free cash flow under the stated definition, and how any shortfall was funded. Then two or three plain sentences on whether profit is becoming cash and why or why not. Label estimates as estimates. The summary is a description of the company's cash record, not advice on owning the shares.
