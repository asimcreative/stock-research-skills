# Stock Research Skills: 18 agent skills for researching a listed company from its annual report, ratios, earnings calls and valuation

**Stock Research Skills is a free, open-source collection of 18 agent skills for researching a listed company: reading the annual report, checking the balance sheet and cash flow, calculating ratios, taking earnings call notes and learning valuation basics. Each skill is a SKILL.md file that tells an AI agent what to gather first, the order of work, the traps to avoid and how to check the result. They use the open Agent Skills format, so they work in Claude Code, Codex, Cursor and other agents.**

[![CI](https://github.com/asimcreative/stock-research-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/asimcreative/stock-research-skills/actions/workflows/ci.yml) [![Skills: 18](https://img.shields.io/badge/skills-18-0c6b4e.svg)](#all-18-skills) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**[Browse and search the skills on the website](https://asimcreative.github.io/stock-research-skills/)**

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
| [accounting-red-flags](skills/accounting-red-flags/SKILL.md) | Screens a company's filings for warning signs that reported earnings may be weaker than they look, such as receivables or inventory growing faster than sales, rising capitalised costs, changed depreciation lives, recurring "one-off" charges, a widening gap to adjusted profit and auditor changes, and turns each into a question with innocent explanations listed. |
| [annual-report-reader](skills/annual-report-reader/SKILL.md) | Guides a first read of a listed company's annual report or yearly filing in a fixed order, from the auditor's opinion and segment note to the statements, notes and risk factors, and turns it into one page of referenced notes. |
| [balance-sheet-health-check](skills/balance-sheet-health-check/SKILL.md) | Checks whether a company can meet its obligations by reading the balance sheet and its notes for liquidity, net debt including leases, debt maturities and covenants, working capital trends, goodwill, pensions and hidden liabilities. |
| [business-model-and-moat-analysis](skills/business-model-and-moat-analysis/SKILL.md) | Describes how a listed company makes money and tests any claimed competitive advantage against evidence in its filings, such as stable gross margins through cost swings, customer retention, returns on capital over a cycle and market share, while listing the threats that could erode it. |
| [cash-flow-quality-check](skills/cash-flow-quality-check/SKILL.md) | Tests whether reported profit turns into cash by comparing operating cash flow with net profit, splitting working capital moves, separating maintenance from growth spending, and computing free cash flow under a stated definition that treats leases, share-based pay and interest consistently. |
| [discounted-cash-flow-basics](skills/discounted-cash-flow-basics/SKILL.md) | Builds a simple two-stage discounted cash flow estimate with every assumption written down, the terminal value's share of the total shown, a sensitivity table across discount rates and growth, and a reverse version that asks what the current price assumes. |
| [dividend-sustainability-check](skills/dividend-sustainability-check/SKILL.md) | Judges whether a company's dividend is covered by its earnings and free cash flow, how debt, capital needs, the business cycle and the stated payout policy affect it, and why a very high yield can signal a cut rather than a bargain. |
| [earnings-call-notes](skills/earnings-call-notes/SKILL.md) | Prepares for and takes structured notes on a company's earnings call or its transcript, capturing guidance changes, new or dropped metrics, answers that dodged the question and shifts in wording since the last call, while keeping facts, quotes and impressions apart. |
| [financial-data-source-check](skills/financial-data-source-check/SKILL.md) | Verifies figures taken from stock data websites, screeners and summaries against the company's own filings, finding mismatches caused by different definitions, adjusted versus statutory profit, trailing periods, currency, units, share counts and stale data, and records where every number came from. |
| [financial-ratio-calculator](skills/financial-ratio-calculator/SKILL.md) | Calculates profitability, efficiency, debt and return ratios such as ROE, ROIC, margins, asset turnover and interest cover from a company's statements, with each formula written out, trailing twelve month figures built correctly, average balances used where they belong, and the cases where a ratio stops meaning anything flagged. |
| [income-statement-analysis](skills/income-statement-analysis/SKILL.md) | Breaks down a company's income statement over several years to show where revenue growth came from (organic, acquired, currency, price or volume), how margins moved at each level, which items were one-offs, and whether earnings per share grew for the right reasons. |
| [industry-primer-builder](skills/industry-primer-builder/SKILL.md) | Builds a short primer on the industry a company operates in before judging the company, covering how money flows through the value chain, what drives demand and costs, the measures insiders use, how cyclical it is, the role of regulation, and which questions separate strong firms from weak ones. |
| [investment-thesis-writer](skills/investment-thesis-writer/SKILL.md) | Turns research on a listed company into a short written thesis with a clear claim, the evidence for it, what the current price seems to assume, the main risks, the specific facts that would prove it wrong, and dates to review it, so the user can test their reasoning later. |
| [management-and-governance-check](skills/management-and-governance-check/SKILL.md) | Reviews who runs and controls a listed company and how they are held to account, covering ownership and voting control, board independence, executive pay measures, related party dealings, auditor and finance chief changes, insider share dealings, and management's record of doing what it said. |
| [peer-comparison-table](skills/peer-comparison-table/SKILL.md) | Builds a fair side-by-side table of a company and its real competitors, choosing peers by what they sell and to whom, aligning fiscal years, currencies, accounting standards and adjusted measures, and using medians so one outlier does not skew the picture. |
| [quarterly-results-review](skills/quarterly-results-review/SKILL.md) | Reviews a company's quarterly or half-year results release against the same period last year, the company's own guidance and any market estimates the user supplies, separating one-off items, working out single-quarter cash flow from year-to-date figures and noting that interim figures are usually reviewed rather than audited. |
| [share-count-and-dilution-check](skills/share-count-and-dilution-check/SKILL.md) | Tracks how a company's share count changes over time and why, separating new shares from share-based pay, acquisitions, convertibles and capital raises from shares bought back, applying the treasury stock method to options, and showing whether profit growth survives on a per-share basis. |
| [valuation-multiples-basics](skills/valuation-multiples-basics/SKILL.md) | Explains and calculates price and enterprise value multiples such as P/E, EV/EBITDA, EV/sales, price to book and free cash flow yield, with market value built from diluted shares, enterprise value bridged item by item, numerators matched to denominators, and the cases where a low multiple is a trap. |

## Good skills to try first

| Your problem | Skill |
| --- | --- |
| I have a 200-page annual report and no idea where to start. | [annual-report-reader](skills/annual-report-reader/SKILL.md) |
| Profit is growing but the company never seems to have any cash. | [cash-flow-quality-check](skills/cash-flow-quality-check/SKILL.md) |
| Two websites show a different P/E for the same stock. | [financial-data-source-check](skills/financial-data-source-check/SKILL.md) |
| I want to know what growth the current share price assumes. | [discounted-cash-flow-basics](skills/discounted-cash-flow-basics/SKILL.md) |
| The dividend yield looks too good to be true. | [dividend-sustainability-check](skills/dividend-sustainability-check/SKILL.md) |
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

### What is fundamental analysis of a stock?

Fundamental analysis studies the business behind a share: what it sells, how profitable it is, how much cash it produces, how much it owes and what the market price implies. Its main sources are the company's own filings, such as the annual report and interim reports.

### Where do I find a company's annual report?

On the company's investor relations page, and in the official filing system of the regulator or stock exchange where it is listed. In the US the yearly filing is the Form 10-K; other countries use their own names and systems.

### What is the difference between P/E and EV/EBITDA?

P/E compares the share price with earnings per share, so it looks only at shareholders. EV/EBITDA compares enterprise value (market value plus debt and other claims, minus cash) with operating earnings before depreciation, so it looks at the whole business regardless of how it is financed.

### Why can reported profit differ from cash flow?

Profit records revenue and costs when they are earned or incurred, while cash flow records when money actually moves. Customers paying late, inventory building up, non-cash charges and capitalised costs all open a gap between the two.

### Is a DCF valuation accurate?

A discounted cash flow estimate is only as good as its assumptions, and small changes in the discount rate or long-term growth move the result a lot. It is most useful for seeing which assumptions matter and what the current price seems to assume, not for a precise value.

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
