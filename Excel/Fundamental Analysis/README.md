# Fundamental Analysis Scorecard: Nvidia, AMD, Micron (Excel)

A fundamental-analysis model that compares three companies from the same industry (semiconductors) on about 40 financial metrics. Each metric gets a **GOOD / AVG / BAD** signal against a sector or peer benchmark; the signals roll up into category scores, an overall score and a verdict. A fair-value estimate gives an **Undervalued / Fairly valued / Overvalued** call, and a one-page **report** for any of the three companies can be exported as a PDF.

The data comes from Yahoo Finance through a Python script: paste the output into the Data sheet and the whole workbook updates. Change the three tickers in Settings to analyse a different peer group.

## Features
- **Ratios:** about 40 metrics for each company, built from TTM (last twelve months) and fiscal-year data
  - Valuation: trailing and forward P/E, PEG, EV/EBIT, EV/EBITDA, EV/Sales, EV/invested capital, P/B, P/FCF, FCF yield, and P/E and EV/EBITDA vs the company's own 4-year average
  - Profitability: gross, operating, net and FCF margins; ROE, ROA, ROIC
  - Financial health: net debt/EBITDA, debt/equity, current ratio, quick ratio, interest coverage
  - Growth: revenue and EPS growth (1 year and 3-year CAGR), FCF growth
  - Shareholder returns: dividend yield, buyback yield, shareholder yield, payout ratio
  - Quality: Piotroski F-score, Altman Z-score
- **Benchmarks and signals:** each metric is compared with an industry benchmark from Aswath Damodaran's dataset (NYU Stern) where available, otherwise with the peer median.
- **History:** four fiscal years plus TTM per company: market cap, enterprise value, P/E, EV/EBITDA, EV/Sales, margins and 4-year average multiples.
- **Piotroski F-score:** nine pass/fail tests comparing the latest fiscal year with the previous one (profitability, leverage and liquidity, efficiency).
- **Altman Z-score:** bankruptcy-risk score from five weighted ratios, with Safe / Grey / Distress zones.
- **Fair value:** relative valuation (the company's own EPS, forward EPS, EBITDA and FCF valued at the average multiples of the other two peers), blended with the analyst consensus target; upside/downside and a valuation verdict.
- **Scorecard:** a 0–100 score per category, a weighted overall score and a Strong / Neutral / Weak verdict.
- **Report:** a one-page A4 summary for the company selected in a dropdown: headline numbers, key metrics with signals, category scores, the fair-value build-up, quality scores, a revenue / net income / FCF chart and a 5-year share price chart. Set up as a print area, ready to save as PDF.


## Workbook structure
| Sheet | Contents |
|---|---|
| **Data** | Output of `get_fundamentals.py`: one row per ticker and item, with TTM and four fiscal years (key = `TICKER\|Item`) |
| **Prices** | Monthly closing prices, last 5 years |
| **Settings** | Tickers, tolerance, verdict thresholds, fair-value weights, category weights, health thresholds |
| **Ratios** | Raw inputs, all metrics, sector benchmark, peer median and signals |
| **HISTORY** | Four fiscal years plus TTM per company, historical multiples and 4-year averages |
| **Piotroski Altman** | Input table (FY0 and FY-1), the nine Piotroski tests and the Altman Z-score components |
| **Fair Value** | Peer multiples, implied share prices, relative and blended fair value, upside and verdict |
| **Scorecard** | Category scores, weighted overall score, verdicts and the numeric signal table with traffic-light icons |
| **REPORT** | One-page printable summary with company selector and charts |


## Data and assumptions
- **Source:** Yahoo Finance via `get_fundamentals.py` (Python, `yfinance`). TTM = sum of the last four quarters for income and cash-flow items; latest quarter for balance-sheet items. The three companies have different fiscal years (Nvidia ends in January, AMD in December, Micron in August), so TTM is used to compare them over the same period.
- **Sector benchmarks:** Aswath Damodaran's industry dataset for semiconductors (January 2026). These are aggregate (market-cap-weighted) values; where no sector value is available, the peer median is used. Damodaran's revenue CAGR covers 5 years and is shown for reference only.
- **Forward EPS and target prices** are analyst consensus estimates. Forward EPS is usually adjusted (non-GAAP), so forward P/E is not fully comparable with trailing P/E.
- **Historical multiples** use market cap (price at fiscal-year end × shares) divided by net income or EBITDA; the 4-year average excludes not-meaningful years.
- **Piotroski and Altman** are computed on the latest fiscal year (FY0, with FY-1 as comparison for Piotroski). Altman uses the market value at fiscal-year end. The Altman model was calibrated on 1960s manufacturers, so for highly valued tech companies it mainly confirms the absence of distress.
- **Limitations:** three peers is a small group; relative valuation inherits any over- or under-valuation of the sector; ratios describe the past while prices reflect expectations. For educational purposes only, not investment advice.

## How to use
1. Run `python get_fundamentals.py NVDA AMD MU` (or three other tickers from the same industry).
2. Paste the **Data** and **Prices** sheets of `fundamentals_data.xlsx` into the matching sheets.
3. Type the tickers in **Settings** in the same order as in the Data sheet, and update the sector benchmarks in Ratios if you change industry.
4. Read the **Scorecard**, then pick a company on the **REPORT** sheet and save it as PDF (File > Save As > PDF).

