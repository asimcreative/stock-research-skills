# Stock Research Skills: 18 agent skills for fundamental analysis of stocks: reading annual reports and 10-Ks, financial ratios, cash flow, earnings calls, DCF and valuation multiples

**Stock Research Skills is a free, open-source collection of 18 agent skills for fundamental analysis of stocks: how to read an annual report or 10-K, analyse the balance sheet and cash flow, calculate ratios such as ROE and ROIC, take earnings call notes, and value a company with P/E, EV/EBITDA or a simple DCF. Each skill is a SKILL.md file that tells an AI agent what to gather first, the order of work, the traps to avoid and how to check the result, and none of them gives buy or sell calls. They use the open Agent Skills format, so they work in Claude Code, Codex, Cursor and other agents.**

[![CI](https://github.com/asimcreative/stock-research-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/asimcreative/stock-research-skills/actions/workflows/ci.yml) [![Skills: 18](https://img.shields.io/badge/skills-18-0c6b4e.svg)](#all-18-skills) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**[Browse and search the skills on the website](https://asimcreative.github.io/stock-research-skills/)**

If these skills save you time, a ⭐ star on GitHub helps other people find them.

> **Note:** These skills are for education and research practice. They are not financial advice, they make no buy or sell calls, and share prices can fall as well as rise. Check facts against the company's filings and talk to a licensed adviser before making investment decisions.

## Install

Choose skills from a list, for any supported agent (needs Node.js 22 or newer):

```bash
npx skills add asimcreative/stock-research-skills
```

Install one skill by name:

```bash
npx skills add asimcreative/stock-research-skills --skill annual-report-reader
```

In Claude Code, add the marketplace once, then install the plugin:

```text
/plugin marketplace add asimcreative/stock-research-skills
/plugin install stock-research-skills@stock-research-skills
```

To install by hand, copy a folder from `skills/` into your agent's skills folder, for example `.claude/skills/`.

## All 18 skills

| Skill | What it does |
| --- | --- |
| [accounting-red-flags](skills/accounting-red-flags/SKILL.md) | Screens a company's annual reports for accounting red flags and weak earnings quality, such as receivables or inventory growing faster than sales, rising capitalised costs, longer depreciation lives, recurring one-off charges, a widening gap to adjusted profit and auditor changes, and turns each into a neutral question with innocent explanations. |
| [annual-report-reader](skills/annual-report-reader/SKILL.md) | Guides a first read of a listed company's annual report or 10-K in a set order, from the auditor's opinion and segment note to the financial statements, notes and risk factors, and turns it into one page of referenced notes. |
| [balance-sheet-health-check](skills/balance-sheet-health-check/SKILL.md) | Checks whether a company can pay its debts by reading the balance sheet and its notes for liquidity ratios, net debt including leases, net debt to EBITDA, debt maturities and covenants, working capital days, goodwill, pensions and hidden liabilities. |
| [business-model-and-moat-analysis](skills/business-model-and-moat-analysis/SKILL.md) | Explains how a listed company makes money and tests any claimed competitive advantage or economic moat against evidence in its filings, such as stable gross margins, customer retention, returns on capital over a cycle and market share, then lists what could wear it down. |
| [cash-flow-quality-check](skills/cash-flow-quality-check/SKILL.md) | Tests whether reported profit turns into cash by comparing operating cash flow with net profit, explaining working capital moves, separating maintenance from growth capex, and calculating free cash flow under one stated definition that treats leases, share-based pay and interest consistently. |
| [discounted-cash-flow-basics](skills/discounted-cash-flow-basics/SKILL.md) | Builds a simple two-stage discounted cash flow (DCF) model with every assumption written down, shows how much of the value comes from the terminal value, prints a sensitivity table across discount rates and terminal growth, and runs a reverse DCF to show what growth the share price implies. |
| [dividend-sustainability-check](skills/dividend-sustainability-check/SKILL.md) | Judges whether a company's dividend is covered by its earnings and free cash flow, using the payout ratio, dividend cover and cash payout, and weighs debt, capital needs, the business cycle and the stated dividend policy, including why a very high dividend yield can signal a cut. |
| [earnings-call-notes](skills/earnings-call-notes/SKILL.md) | Prepares for and takes structured notes on a company's earnings call or its transcript, capturing guidance changes, new or dropped metrics, answers that dodged the question and shifts in wording since the last call, with facts, short quotes and impressions kept apart. |
| [financial-data-source-check](skills/financial-data-source-check/SKILL.md) | Verifies figures from stock data websites, screeners and summaries against the company's own filings, finds mismatches caused by adjusted versus statutory profit, trailing periods, currency, units, share counts and stale data, and keeps a source log for every number. |
| [financial-ratio-calculator](skills/financial-ratio-calculator/SKILL.md) | Calculates financial ratios from a company's statements, including ROE, ROIC, ROA, gross, operating and net margin, asset turnover, interest cover and debt ratios, with each formula written out, trailing twelve month figures built correctly, average balances where they belong, and the cases where a ratio stops meaning anything. |
| [income-statement-analysis](skills/income-statement-analysis/SKILL.md) | Breaks down a company's income statement over several years to show where revenue growth came from (organic, acquired, currency, price or volume), how gross and operating margins moved, which items were one-offs, and whether earnings per share grew for the right reasons. |
| [industry-primer-builder](skills/industry-primer-builder/SKILL.md) | Builds a short industry analysis before judging a company, covering how money flows through the value chain, what drives demand and costs, the key metrics insiders use, how cyclical the sector is, the role of regulation, and the questions that separate strong firms from weak ones. |
| [investment-thesis-writer](skills/investment-thesis-writer/SKILL.md) | Turns research on a listed company into a short written investment thesis with a clear claim, the evidence for it, what the current price seems to assume, the bear case, specific risks, the facts that would prove it wrong, and dates to review it. |
| [management-and-governance-check](skills/management-and-governance-check/SKILL.md) | Reviews who runs and controls a listed company and how they are held to account, covering major shareholders and voting control, board independence, executive pay measures, related party deals, auditor and finance chief changes, insider buying and selling, and management's record of keeping its promises. |
| [peer-comparison-table](skills/peer-comparison-table/SKILL.md) | Builds a fair side-by-side comparison of a company and its real competitors, choosing peers by what they sell and to whom, aligning fiscal years, currencies, accounting standards and adjusted measures, and using medians and ranges so one outlier does not skew the picture. |
| [quarterly-results-review](skills/quarterly-results-review/SKILL.md) | Reviews a company's quarterly or half-year earnings release against the same period last year, the company's own guidance and any analyst estimates the user supplies, separating one-off items, working out single-quarter cash flow from year-to-date figures, and noting that interim figures are usually reviewed rather than audited. |
| [share-count-and-dilution-check](skills/share-count-and-dilution-check/SKILL.md) | Tracks how a company's share count changes and why, separating new shares from stock-based compensation, acquisitions, convertibles and capital raises from shares bought back, applying the treasury stock method to options, and showing whether growth survives on a per-share basis. |
| [valuation-multiples-basics](skills/valuation-multiples-basics/SKILL.md) | Explains and calculates valuation multiples such as P/E, EV/EBITDA, EV/EBIT, EV/sales, price to book and free cash flow yield, with market cap built from diluted shares, enterprise value bridged item by item, numerators matched to denominators, and the cases where a low multiple is a value trap. |

## Good skills to try first

| Your problem | Skill |
| --- | --- |
| I have a 200-page annual report and no idea where to start. | [annual-report-reader](skills/annual-report-reader/SKILL.md) |
| Profit keeps growing but the company never seems to have any cash. | [cash-flow-quality-check](skills/cash-flow-quality-check/SKILL.md) |
| Two websites show a different P/E for the same stock. Which one is right? | [financial-data-source-check](skills/financial-data-source-check/SKILL.md) |
| How do I do a DCF, and what growth is the current share price assuming? | [discounted-cash-flow-basics](skills/discounted-cash-flow-basics/SKILL.md) |
| The dividend yield looks too good to be true. Is it about to be cut? | [dividend-sustainability-check](skills/dividend-sustainability-check/SKILL.md) |
| I own a stock but cannot say clearly why, or what would make me sell. | [investment-thesis-writer](skills/investment-thesis-writer/SKILL.md) |

## Who it is for

For individual investors, students, investment club members and junior analysts who want to understand a company from its own filings instead of headlines and data sites. Each skill turns one research job into clear steps with formulas, worked examples using made-up numbers, checklists and output templates, and keeps facts, sources and opinions apart. The skills teach a research process. They never tell anyone to buy or sell.

## How a skill works

1. The agent sees only the name and description of each installed skill.
2. When your request matches a description, the agent loads the full instructions.
3. The agent follows the steps, checks the result, and tells you what it did and what it could not check.

You can also name a skill yourself: "Use the annual-report-reader skill."

## What is in each skill

- **A clear trigger:** the situations and the words people use when they need it.
- **The order of work:** what to find out first and what to do next.
- **Known traps:** the mistakes that cause real problems.
- **Proof:** how to check that the result is right.
- **Limits:** what needs your decision or approval, and what the agent must not guess.

## Quality checks

`npm test` runs on every change. It checks the format of every skill, every relative link, the syntax of code samples, filler wording and promises that cannot be kept, and how much text any two skills share. It cannot prove that advice fits your situation, so review what your agent does.

## FAQ

### How do I do fundamental analysis of a stock?

Start with the company's own filings, such as the annual report (Form 10-K in the US) from its investor relations page or the regulator's filing system. Learn how the business makes money, then check revenue growth and margins, cash flow, debt and share count, and only then compare the share price with what the business earns.

### What is a good P/E ratio?

There is no single good P/E. It depends on the industry, growth, debt, interest rates and where the business is in its cycle, so compare it with the company's own history and close peers, and check whether it uses statutory or adjusted earnings. A low P/E at peak profits can be a value trap.

### What is the difference between P/E and EV/EBITDA?

P/E compares the share price with earnings per share, so it looks only at shareholders. EV/EBITDA compares enterprise value (market value plus debt and other claims, minus cash) with operating earnings before depreciation and amortisation, so it looks at the whole business regardless of how it is financed.

### How do you calculate free cash flow?

The common simple version is cash from operations minus capital expenditure, including spending on intangible assets. There is no single official definition, so write down the one you use; for IFRS reporters also subtract lease payments, which sit in financing cash flow, so companies that lease and own assets compare fairly.

### Is a DCF valuation accurate?

A discounted cash flow estimate is only as good as its assumptions, and small changes in the discount rate or terminal growth move the result a lot. It is most useful for seeing which assumptions matter and what growth the current price implies, not for a precise value.

### Can these skills tell me which stocks to buy?

No. They teach a research process and help organise evidence, but they make no buy or sell recommendations. Investment decisions are yours, and personal advice should come from a licensed adviser.

### What are agent skills?

An agent skill is a folder with a SKILL.md file: a short description that says when it applies, and instructions for doing one kind of task well. The agent reads the full instructions only when your request matches the description.

### Which tools can use these skills?

Any agent that supports the open Agent Skills format, including Claude Code, Codex, Cursor and GitHub Copilot. The files are plain Markdown, so you can also paste one into any chat assistant.

### Are these skills free for commercial work?

Yes. The MIT license covers personal, client and commercial use.

### Can I suggest or fix a skill?

Yes. Open an issue or a pull request at https://github.com/asimcreative/stock-research-skills. Corrections with a source are the most welcome.

## See also

- [web-dev-skills](https://github.com/asimcreative/web-dev-skills): 410 agent skills for web developers
- [More open-source projects by the author](https://github.com/asimcreative)

If a skill saved you time, a star helps other people find it.

## License and author

[MIT](LICENSE). Made by [Muhammad Asim Saleem](https://www.asimsaleem.dev), a full-stack developer from Karachi, Pakistan.
