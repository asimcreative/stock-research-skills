---
name: share-count-and-dilution-check
description: Tracks how a company's share count changes and why, separating new shares from stock-based compensation, acquisitions, convertibles and capital raises from shares bought back, applying the treasury stock method to options, and showing whether growth survives on a per-share basis. Use when someone asks "how much share dilution is there", "are buybacks offsetting stock compensation", "basic vs diluted shares", "why is EPS growing slower than profit" or "check the share count".
license: MIT
---

# Share Dilution, Buybacks and Stock-Based Compensation Check

An owner's slice of the company shrinks every time new shares are issued and grows when shares are bought back and cancelled. A company can double its profit and still give each shareholder less if it doubled the share count to get there. This skill builds a history of the share count, names the sources of change, and restates growth per share. It explains the arithmetic only; whether the dilution is acceptable is for the user to judge.

## Data to pull

- Basic and diluted weighted average share counts from the income statement or EPS note for five or more years.
- Shares outstanding at each year end, from the equity note or cover page of the filing.
- The share-based payment note: options and restricted share units outstanding, exercise prices, vesting, and the yearly expense.
- Convertible bonds, warrants and preferred shares that can convert, with conversion prices.
- Buyback amounts in money and shares, from the cash flow statement and equity note.
- Shares issued for acquisitions or in capital raises.

## Basic, diluted and the gap

Basic shares count only shares in issue. Diluted shares add shares that would exist if options, units and convertibles were turned into shares, where doing so would lower EPS. The weighted average is used in EPS because shares were in issue for different parts of the year.

For valuation, use the latest diluted count rather than last year's weighted average, so the market value reflects today's claims.

## Treasury stock method for options

```text
extra shares = options in the money
             - (options x exercise price) / current share price
```

The idea: when options are exercised, the company receives the exercise price and is assumed to use that money to buy back shares at the current price.

Hypothetical: 4 million options with an exercise price of 10, share price 25. Money received 40 million buys back 1.6 million shares. Net extra shares = 4 - 1.6 = 2.4 million. Restricted units have no exercise price, so a simple estimate counts all units expected to vest. The accounting rules for diluted EPS also treat the cost not yet expensed as if it were money received, so the company's reported diluted count can be lower than this simple estimate. Say which one is used.

For convertibles, check the conversion price against the share price and read the terms. Some can be settled in cash, which changes the share effect.

## Explaining the change

Build a bridge for each year:

```text
shares at start
+ issued under share-based pay
+ issued for acquisitions
+ issued in capital raises or conversions
- bought back and cancelled (or held in treasury)
= shares at end
```

Gross dilution from share-based pay is often hidden by buybacks. Hypothetical: over five years the count went from 100 million to 110 million while the company bought back 5 million. Gross new shares were 15 million. The buybacks cost real cash, and the company still has 10% more shares.

Also compare the yearly share-based payment expense with free cash flow. When it is a large share, the cash flow figure that adds it back overstates what is left for owners.

## Growth per share

```text
per-share growth = (1 + total growth) / (1 + share count growth) - 1
```

Continuing the example: net profit up 30% over five years, shares up 10%. Profit per share is up 1.30 / 1.10 - 1 = 18.2%, not 30%. Apply the same to revenue, free cash flow and book value.

## Buybacks: what to check

- Did the share count actually fall, or did buybacks only offset new issuance?
- Were they paid from free cash flow or with debt?
- At what prices? Buying heavily at high prices and issuing at low ones transfers value away from staying owners. The equity note often gives the average price.
- Do executive pay targets reward per-share measures that buybacks can lift?

## Results

A five-year table with basic and diluted shares, the change bridge, share-based expense against free cash flow, buyback cash, and per-share growth of the main measures. Add two or three sentences on whether owners' slices grew or shrank and why. The check describes the record; it does not tell the user to buy, hold or sell.
