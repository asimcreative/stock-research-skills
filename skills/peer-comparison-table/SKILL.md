---
name: peer-comparison-table
description: Builds a fair side-by-side comparison of a company and its real competitors, choosing peers by what they sell and to whom, aligning fiscal years, currencies, accounting standards and adjusted measures, and using medians and ranges so one outlier does not skew the picture. Use when someone asks "compare this company with its competitors", "who are the peers", "build a comps table", "is this margin good for the industry" or "how does it stack up against rivals".
license: MIT
---

# Peer Comparison Table for Comparable Company Analysis

A number means little alone. An operating margin of 12% is strong for a grocer and weak for a software firm. Comparing a company with its peers tells the user what is normal in that industry and where this company stands out. The hard part is not the arithmetic. It is choosing honest peers and making sure every figure in the table was measured the same way.

## Choosing the peers

Ask the user which company is the subject, then propose peers and explain each choice. Good peers share most of these:

- The same products or services, sold to the same kind of customer.
- A similar business model: subscription versus one-off sales, owning assets versus licensing, selling direct versus through distributors.
- Exposure to similar markets and regions.
- A size close enough that scale advantages do not dominate.

Industry codes from index providers are a starting point, not an answer. A conglomerate may sit in one code while most of its profit comes from elsewhere. Use the segment notes: if only one division competes with the subject, compare that division where the figures allow, and say when they do not.

Four to eight peers is usually enough. Fewer than three gives no sense of the range. Write down peers that were considered and left out, and why.

## Making the numbers comparable

- **Periods.** Align fiscal years as closely as possible, or use trailing twelve months for everyone. Note any mismatch, such as one company's year ending in March and another's in December.
- **Currency.** Ratios and growth rates need no conversion. Absolute figures such as revenue do. Convert at a stated rate and date, and say whether it is the period average (for income statement items) or the closing rate (for balance sheet items).
- **Accounting standards.** IFRS and US GAAP treat some items differently, such as development costs and operating leases. Under IFRS 16 nearly all leases are on the balance sheet and lease costs sit below EBITDA. Under US GAAP operating lease costs stay in operating expenses. Comparing EBITDA across the two without adjusting overstates IFRS reporters. Either adjust or use operating profit (EBIT) and note it.
- **Adjusted measures.** Each company defines its own adjusted profit. Use statutory figures across the table, or rebuild adjusted figures with one rule applied to all. Never mix one company's statutory with another's adjusted.
- **One-offs.** A large gain or write-down in one company's year makes its single-year figures misleading. Show a note or a column with the item removed.

## The table

Pick columns that matter for the industry. A general set:

```text
Company | Year end | Currency | Revenue | Revenue growth (organic if known)
        | Gross margin | Operating margin | ROIC | Net debt / EBITDA
        | Cash conversion | Diluted share count change (3 yr)
```

Valuation multiples can be added in their own block if the user wants them; keep operating quality and price apart so the table answers one question at a time.

At the bottom, show the median and the range (lowest to highest) for each column. Use the median rather than the average, because a single unusual company can drag an average far from what is typical. With four to eight companies, a range says more than any summary number.

## Reading it

- Where does the subject sit for each column: top, middle or bottom of the range?
- When it stands out, find the reason in the filings. A higher margin might come from a better product mix, a different accounting policy, or a one-off. Say which, with the source.
- Look for consistent patterns across columns. High margins with low asset turnover can be the same strategy as low margins with high turnover; compare returns on capital to see which earns more.
- Watch for survivorship. A peer list built from companies still listed today leaves out those that failed, which can make the industry look safer than it was.

## Hand-over checklist

- Every figure has a source document and period.
- Each column header says how it was calculated.
- Mismatches in period, currency or standard are listed under the table.
- Peers left out are named, with the reason.
- Comments describe differences; they do not rank the shares as buys.

Industry data and company disclosures change every reporting season. Date the table and suggest the user refresh it when new results come out.
