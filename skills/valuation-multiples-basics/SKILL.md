---
name: valuation-multiples-basics
description: Explains and calculates valuation multiples such as P/E, EV/EBITDA, EV/EBIT, EV/sales, price to book and free cash flow yield, with market cap built from diluted shares, enterprise value bridged item by item, numerators matched to denominators, and the cases where a low multiple is a value trap. Use when someone asks "what is the P/E ratio", "is this stock cheap", "how do I calculate enterprise value", "EV/EBITDA explained" or "compare valuations".
license: MIT
---

# Valuation Multiples: P/E, EV/EBITDA and Enterprise Value

A multiple divides what the market charges for a company by something the company produces, such as earnings, cash or sales. Multiples are quick and widely quoted, and they are easy to get wrong. The commonest error is pairing a number that belongs to shareholders with one that belongs to all capital providers. This skill builds each multiple from the parts, so the user can see what the number does and does not say. A multiple describes the price; it never shows on its own that a share is a bargain.

## Inputs

- Share price and its date, given by the user or read from a current source they choose. Do not quote prices from memory.
- Diluted share count from the latest filing (including options, restricted shares and convertible bonds that are in the money).
- Borrowings, lease liabilities, cash, minority interests, preferred shares, and investments in associates, from the latest balance sheet.
- Earnings, EBITDA, sales, book value and free cash flow for the period chosen: last full year, trailing twelve months, or a forecast the user supplies with its source.

## Market value and enterprise value

```text
market capitalisation = share price x diluted shares
enterprise value      = market capitalisation
                      + borrowings + lease liabilities (when paired with post-lease EBITDA)
                      + minority interests + preferred shares
                      - cash and short-term investments
                      - investments in associates (optional, if their profit is not in the denominator)
```

Enterprise value is the price for the whole business, before deciding who owns which slice. That is why it pairs with measures earned for everyone (sales, EBITDA, operating profit), while market capitalisation pairs with measures left for shareholders (net profit, book equity, free cash flow to equity).

## Matching pairs

| Multiple | Numerator | Denominator | Belongs to |
| --- | --- | --- | --- |
| P/E | price per share | diluted EPS | Shareholders |
| Earnings yield | diluted EPS | price per share | Shareholders (inverse of P/E) |
| Price to book | market cap | shareholders' equity | Shareholders |
| FCF yield | free cash flow to equity | market cap | Shareholders |
| EV/sales | enterprise value | revenue | All capital |
| EV/EBITDA | enterprise value | EBITDA | All capital |
| EV/EBIT | enterprise value | operating profit | All capital |

EV/EBIT is often better than EV/EBITDA for comparing companies with very different levels of capital spending, because EBIT charges for asset wear.

## Worked example

Hypothetical. Price 20.00, diluted shares 50 million, so market cap 1,000 million. Borrowings 300, leases 100, cash 150, minority interests 50. Enterprise value = 1,000 + 300 + 100 + 50 - 150 = 1,300.

- Net profit to shareholders 70, so diluted EPS = 1.40 and P/E = 20.00 / 1.40 = 14.3.
- EBITDA after the lease adjustment 200, so EV/EBITDA = 6.5.
- Operating profit 120, so EV/EBIT = 10.8.
- Free cash flow to equity 55, so FCF yield = 55 / 1,000 = 5.5%.

If someone had used enterprise value over net profit, they would have got 18.6, a number that means nothing.

## When a low multiple is not cheap

- **Peak earnings.** A cyclical company often shows its lowest P/E when profits are at their highest, just before they fall. Look at earnings across a full cycle.
- **One-off gains.** A gain on an asset sale lifts this year's earnings and lowers the P/E. Use earnings without it.
- **Debt.** A low P/E with heavy debt can look the same as a higher P/E with none. EV-based multiples show the difference.
- **Shrinking business.** A low multiple may simply reflect falling sales or a business model under threat.
- **Accounting differences.** IFRS and US GAAP treat leases and some development costs differently, which shifts EBITDA. See the peer comparison skill for how to align them.
- **Banks and insurers.** EV/EBITDA does not apply. Price to book and P/E are the usual starting points, with their own sector caveats.

## Forward or trailing

Trailing multiples use reported numbers that can be checked. Forward multiples use forecasts, which come from someone's estimate. When using a forward number, name the source and date of the forecast, and show the trailing number beside it.

## Give the answer

Show the bridge from price to market cap to enterprise value, the multiples with their formulas, and the same multiples for the company's own past and for peers if available. Say what the multiple implies in plain words, for example "the market pays about 14 times last year's earnings". Then state the limits: multiples compare prices, they do not measure quality, and they are not a buy or sell signal. Decisions and any personal advice belong with the user and a licensed adviser.
