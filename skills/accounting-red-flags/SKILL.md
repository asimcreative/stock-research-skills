---
name: accounting-red-flags
description: Screens a company's filings for warning signs that reported earnings may be weaker than they look, such as receivables or inventory growing faster than sales, rising capitalised costs, changed depreciation lives, recurring "one-off" charges, a widening gap to adjusted profit and auditor changes, and turns each into a question with innocent explanations listed. Use when someone asks "are there red flags in the accounts", "could the earnings be manipulated", "is this company cooking the books", or "check the quality of earnings".
license: MIT
---

# Accounting Red Flags

Accounting standards leave room for judgement, and pressure to hit targets can push those judgements in one direction. Most red flags have ordinary explanations. A few lead to real problems. This skill runs a set of checks across several years of filings, records what each one shows, lists the innocent explanations next to the worrying ones, and ends with questions rather than conclusions. It does not accuse anyone of fraud, and it says so in the output.

## Material

- Five years of full annual reports (statements and notes), plus the latest interim report.
- The accounting policies note from each year, so changes can be spotted.
- Auditor's reports for the same years.
- Cash flow statements.

## The checks

Work through each one and fill in a row of the results table.

1. **Receivables against sales.** Compute receivable days each year. Rising days can mean looser credit terms, slower-paying customers, or revenue recorded before it was really earned. Also check for a jump in "contract assets" or "accrued income", which are revenue earned but not yet billed.
2. **Inventory against cost of sales.** Rising inventory days can mean stock that will not sell at full price, or costs held in inventory instead of expensed.
3. **Profit against operating cash.** Persistent gaps, with profit high and cash low, are the most general warning. See the cash flow quality check.
4. **Capitalised costs.** Development costs, software, customer acquisition costs or interest added to assets instead of expensed. Compare their growth with revenue, and read the policy for changes.
5. **Depreciation and amortisation lives.** A change to longer asset lives lowers yearly expense and raises profit. Look in the policies note for changed useful lives and for the effect, if disclosed.
6. **Recurring one-offs.** Restructuring or "exceptional" charges in most years. Also exceptional gains that keep appearing.
7. **Adjusted against statutory profit.** A gap that grows over time, or new exclusions each year.
8. **Provisions and reserves.** Big provisions in a bad year followed by releases that lift later profit. Check the movement table in the provisions note.
9. **Revenue recognition policy.** Changes in when revenue is recognised, long-term contracts using percentage of completion, or bill-and-hold arrangements.
10. **Goodwill.** Goodwill from a business that is clearly struggling, with no impairment. Read the impairment test assumptions for growth and discount rates that look generous.
11. **Related parties.** Sales to, or purchases from, entities linked to directors or major shareholders.
12. **Auditor and finance team.** Auditor resignation or change, qualified opinions, several finance chiefs in a short time, late filings.
13. **Off-balance sheet and financing tricks.** Factoring of receivables, supplier finance programmes, guarantees, and special purpose entities.
14. **Acquisition churn.** Frequent acquisitions make year-to-year comparison hard and can hide weak organic performance. Watch for repeated "acquisition-related" costs excluded from adjusted profit.

## Results table

```text
Check | Years showing it | Size of effect | Innocent explanations | Worrying explanations | Question to ask | Source
```

Hypothetical row: "Receivable days 62, 64, 71, 80, 91 | rising four years | about 100 tied up against the earlier level | new large customers on longer terms; shift to selling to governments | revenue booked early; customers not paying | What share of receivables is overdue, and what are the terms with the largest customers? | note 15 each year".

## Reading the results together

One flag on its own is weak evidence. Several flags pointing the same way are stronger: receivable days rising, cash conversion falling, capitalised costs rising and the adjusted gap widening all suggest earnings that rely more on judgement each year. Even then, the right output is a set of questions, not a verdict. Check whether the company has already explained the pattern in its notes or on a call.

There are published scoring models that combine ratios like these into a single number. If the user asks for one, explain that they were built on particular samples and periods, can flag sound companies and miss problem ones, and should not replace reading the notes.

## Output and wording

Give the results table, a short paragraph on any pattern across checks, and the list of questions. Begin the summary with a line such as "These are questions raised by the filings, not findings of wrongdoing." Use neutral words. If the user intends to publish claims about a named company or person, warn them that defamation law applies and that they should get legal advice before publishing allegations. The screen is a research aid and not a recommendation about the shares.
