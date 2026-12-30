---
name: discounted-cash-flow-basics
description: Builds a simple two-stage discounted cash flow (DCF) model with every assumption written down, shows how much of the value comes from the terminal value, prints a sensitivity table across discount rates and terminal growth, and runs a reverse DCF to show what growth the share price implies. Use when someone asks "how do I do a DCF", "intrinsic value calculation", "what is this company worth", "what growth is priced in", "reverse DCF" or "check my DCF assumptions".
license: MIT
---

# DCF Valuation: Simple Discounted Cash Flow and Reverse DCF

A discounted cash flow (DCF) estimate says: if the business produces these cash flows, and money in the future is worth less than money now at this rate, the business is worth about this much today. Every part of that sentence is an assumption. The value of doing a DCF is less the final number and more seeing which assumptions the answer depends on. This skill builds a plain two-stage model, shows how sensitive it is, and turns it around to ask what the market price already assumes. It never presents the result as a fair value or a target price.

## Agree the setup with the user

- **Which cash flow.** This skill uses free cash flow to the firm: operating cash flow minus capital spending, before interest. Discount it at a rate for the whole firm, then subtract net debt to reach equity. Mixing a cash flow to equity with a firm-wide rate, or the reverse, is the classic error.
- **Starting cash flow.** A normal year, not a peak or a trough. For cyclical companies, use an average across a cycle and say so. Start from operating cash flow minus all capital spending (tangible and intangible). If interest paid sits inside operating cash flow, add it back, after tax, because the firm-wide rate already pays lenders. If lease payments are not subtracted, lease liabilities must go into net debt in the bridge. The simple free cash flow in the cash flow quality check is a to-equity figure, so adjust it before using it here.
- **Stage one.** A period of five to ten years with an explicit growth rate, or a year-by-year path.
- **Discount rate.** It reflects the return investors demand for the risk. There are formal methods (such as a weighted average cost of capital), but each input to them is an estimate too. Ask the user for a rate, or show a range. Do not state current interest rates or market risk premiums from memory; they change, so the user should check a current source.
- **Terminal growth.** Growth forever after stage one. It must be below the discount rate, and it should not exceed the long-run growth of the economy the company sells into, since no company can outgrow its economy forever. Keep the discount rate, growth and cash flows in the same terms: all nominal (including inflation) or all real, and all in the same currency.
- **Bridge to equity.** Net debt including leases if the cash flow is before lease payments, minority interests, and other claims such as pension deficits. Diluted share count.

## The arithmetic

```text
FCF_t           = FCF_0 x (1 + g)^t                   for t = 1..N
PV of stage one = sum of FCF_t / (1 + r)^t
terminal value  = FCF_N x (1 + g_terminal) / (r - g_terminal)
PV of terminal  = terminal value / (1 + r)^N
enterprise value = PV of stage one + PV of terminal
equity value    = enterprise value - net debt - other claims
per share       = equity value / diluted shares
```

A small script in this folder, [dcf.py](dcf.py), does this and prints a sensitivity table. Give it `--price` as well and it also solves for the stage-one growth that the price implies. It uses only the Python standard library. The script works in years and treats each cash flow as arriving at the year end; some analysts discount from mid-year instead, which gives a somewhat higher value. Say which convention is used.

## Worked example

All hypothetical. Last year's free cash flow 100. Growth 6% a year for five years. Discount rate 10%. Terminal growth 2%. Net debt 300. Diluted shares 50.

- Stage-one cash flows: 106.0, 112.4, 119.1, 126.2, 133.8. Present values: 96.4, 92.9, 89.5, 86.2, 83.1. Sum 448.0.
- Terminal value: 133.8 x 1.02 / (0.10 - 0.02) = about 1,706. Present value: 1,706 / 1.10^5 = about 1,059.
- Enterprise value about 1,508. Equity 1,508 - 300 = 1,208. Per share about 24.

Note that 70% of the value comes from the terminal value: from years the model does not even describe. That is normal for a DCF and the reason to treat the result with humility.

## Sensitivity is the real answer

Show a grid. From the same example:

```text
per share        terminal 1%   terminal 2%   terminal 3%
discount  9%         25.17         28.55         33.07
discount 10%         21.61         24.15         27.41
discount 11%         18.77         20.73         23.18
```

A one-point change in one input moves the answer by about 10% to 18%. Moving both at once shifts it anywhere from about 22% lower to 37% higher. Present the range, not the centre. If the user's decision would change within that range, the DCF has not settled anything, and that is useful to know.

## Reverse it: what does the price assume?

Instead of guessing growth, take the current share price, rebuild equity and enterprise value from it, and solve for the stage-one growth that makes the model match. Then ask whether that growth is plausible against the company's history and its market. Saying "the price implies 12% growth for ten years, and the company has grown 5% a year for the last ten" is a clearer statement than a single fair value. With the worked example's inputs, the script shows that a price of 30 implies about 10.3% growth a year for five years, against the 6% assumed. Hold the other inputs fixed when solving, and say so, because a different discount rate gives a different implied growth. The user supplies the current price; do not quote one from memory.

## Common mistakes to catch

- Growth assumed for stage one far above what the company has achieved, with no reason given.
- Margins that expand every year without a stated cause.
- Capital spending that falls while revenue grows fast. Growth needs investment.
- Share-based pay ignored: either subtract it as a cost or use a diluted share count that grows.
- Terminal growth at or above the discount rate, which makes the formula break down.
- A terminal cash flow that assumes growth with no reinvestment. Growth forever needs investment forever: roughly, reinvestment as a share of after-tax operating profit = growth / return on new capital. A business growing 3% a year at a 10% return on new capital must reinvest about 30% of its after-tax operating profit, so a final-year cash flow taken from a period of low capital spending overstates the terminal value.
- Counting cash twice: once in the cash flows and again in the net debt bridge.
- Using today's share count for a company that issues many new shares each year.

## How to present it

List every assumption with its reason, show the sensitivity grid, the terminal share of value, and the reverse result if done. State plainly that the output is an estimate built on the user's assumptions, that small changes move it a lot, and that it is not advice to buy or sell. Anyone relying on a valuation for a real decision should get it reviewed by a qualified professional.
