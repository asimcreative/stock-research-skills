---
name: balance-sheet-health-check
description: Checks whether a company can pay its debts by reading the balance sheet and its notes for liquidity ratios, net debt including leases, net debt to EBITDA, debt maturities and covenants, working capital days, goodwill, pensions and hidden liabilities. Use when someone asks "how much debt does this company have", "is the balance sheet strong", "how to analyse a balance sheet", "what is net debt", "current ratio" or "can they pay their debts" for a non-financial company.
license: MIT
---

# Balance Sheet Analysis: Debt, Liquidity and Net Debt

A company rarely fails because profit dipped. It fails because cash ran out when a bill or a loan fell due. The balance sheet is a snapshot of what the company owns and owes on one date, and the notes explain when those debts must be paid. This skill tests the snapshot for strain. It suits ordinary trading and industrial companies. Banks, insurers and other financial firms have balance sheets that work differently and need their own measures, so say so if the user brings one.

## Collect

- Balance sheets for the last three to five year ends, and the latest interim one.
- Notes on borrowings (amounts, interest type, maturity dates, security), leases, provisions, pensions, contingent liabilities and commitments, and any note on financial covenants.
- Revenue, operating profit and EBITDA for the same periods, to scale the debt.
- Currency and units, and the balance sheet date. Seasonal businesses can look very different at different year ends.

## Liquidity: the next twelve months

```text
current ratio   = current assets / current liabilities
quick ratio     = (current assets - inventory) / current liabilities
cash cover      = cash and equivalents / debt due within 12 months
```

Ratios alone mislead. A supermarket can run safely with a current ratio below 1 because customers pay at the till and suppliers are paid later. A builder with the same ratio may be in trouble. Compare with the company's own history and close peers.

## Debt: size and timing

Build net debt from the notes, not from a data site:

```text
net debt = short-term borrowings + long-term borrowings
         + lease liabilities (if the debt measure is paired with an EBITDA that excludes lease costs)
         - cash and short-term deposits that are freely available
```

Keep the pairing consistent. Under IFRS 16, and for finance leases under US GAAP, lease costs leave operating expenses, which raises EBITDA. If EBITDA includes that lift, the lease liabilities belong in debt. Cash held in restricted accounts or in countries with currency controls may not be usable to repay debt; the notes sometimes say so.

Hypothetical example: borrowings 800, lease liabilities 200, cash 150. Net debt is 800 + 200 - 150 = 850. EBITDA, with lease costs already excluded, is 400, so net debt is about 2.1 times EBITDA (850 / 400 = 2.125). Of the borrowings, 300 falls due within twelve months, against cash of 150. The company must refinance or generate the difference, so the question becomes whether lenders will roll it over and at what rate.

Then read:

- **Maturity profile.** A large amount due in one year is a refinancing risk, especially when credit is tight.
- **Fixed or floating.** Floating-rate debt raises interest cost when rates rise.
- **Currency of the debt.** Debt in a currency the company does not earn in can grow when exchange rates move.
- **Covenants.** Limits such as maximum debt to EBITDA or minimum interest cover. Note how much headroom exists. A breach can let lenders demand early repayment. Covenant definitions are set in the loan agreement and often differ from the reported figures (for example, leases excluded or certain costs added back), so use the company's own covenant figure where it discloses one, and do not assume headroom from reported numbers.
- **Interest cover.** Operating profit divided by interest expense. Low cover leaves little room for a bad year.

## Working capital trend

Compute the days for each year and watch the direction:

```text
receivable days = trade receivables / revenue x 365
inventory days  = inventory / cost of sales x 365
payable days    = trade payables / cost of sales x 365
```

Hypothetical: receivables 300 on revenue 1,200 is about 91 days. Last year it was 200 on 1,000, about 73 days. Customers are paying more slowly, or sales are being booked on looser terms. Either way, cash is being tied up. Rising inventory days can mean stock that will not sell. Payable days that jump may mean the company is stretching suppliers, which cannot go on forever. Ask whether supplier finance or receivables factoring is in use; the notes or policies may mention it, and it can make these figures look better than the underlying business.

## Soft assets and hidden debts

- **Goodwill and acquired intangibles.** Compare them with equity. When they are most of the equity, the tangible cushion for lenders is thin, and a write-down can wipe out reported equity.
- **Pension deficits.** A defined benefit plan in deficit is a debt to former staff. Note the deficit and any agreed recovery payments.
- **Provisions and contingent liabilities.** Legal cases, environmental clean-up, warranty claims. Read what is recognised and what is only disclosed.
- **Guarantees and commitments.** Purchase commitments and guarantees for joint ventures can turn into cash outflows.
- **Negative equity.** It can come from losses, or from buybacks and dividends larger than retained profit. The cause matters. Ratios using equity stop meaning anything here.

## Write the verdict

Three short parts, with note references:

1. Can the company meet what falls due in the next twelve months from cash and expected cash flow?
2. How heavy is the debt relative to earnings, and how close are any covenants?
3. What is moving the wrong way: working capital, maturities, pension, soft assets?

Present it as an assessment of financial strain, with the evidence, not as a view on the share price. Accounting and disclosure rules differ by country, so where a figure depends on local rules, say which standard the company uses and suggest the user confirm the reading with a qualified accountant if the decision rests on it.
