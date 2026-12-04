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
  - Market: beta, distance from the 52-week high
- **Benchmarks and signals:** each metric is compared with an industry benchmark from Aswath Damodaran's dataset (NYU Stern) where available, otherwise with the peer median. Valuation, profitability and growth are relative signals (better or worse than the benchmark by more than a tolerance); financial-health metrics use absolute thresholds (is the company safe?). Not-meaningful values (e.g. a P/E with losses) get no signal.
- **History:** four fiscal years plus TTM per company: market cap, enterprise value, P/E, EV/EBITDA, EV/Sales, margins and 4-year average multiples.
- **Piotroski F-score:** nine pass/fail tests comparing the latest fiscal year with the previous one (profitability, leverage and liquidity, efficiency).
- **Altman Z-score:** bankruptcy-risk score from five weighted ratios, with Safe / Grey / Distress zones.
- **Fair value:** relative valuation (the company's own EPS, forward EPS, EBITDA and FCF valued at the average multiples of the other two peers), blended with the analyst consensus target; upside/downside and a valuation verdict.
- **Scorecard:** a 0–100 score per category (GOOD = 100, AVG = 50, BAD = 0), a weighted overall score and a Strong / Neutral / Weak verdict.
- **Report:** a one-page A4 summary for the company selected in a dropdown: headline numbers, key metrics with signals, category scores, the fair-value build-up, quality scores, a revenue / net income / FCF chart and a 5-year share price chart. Set up as a print area, ready to save as PDF.

## Results (data downloaded 30/11/2026, $ millions unless stated)

| | NVDA | AMD | MU |
|---|---|---|---|
| Share price | $150.49 | $424.54 | $646.95 |
| P/E (trailing) | 16.2x | 92.3x | 8.7x |
| EV/EBITDA | 15.4x | 61.5x | 6.4x |
| Operating margin | 65.2% | 17.7% | 74.6% |
| ROIC | 81.0% | 12.5% | 84.5% |
| Revenue CAGR, 3 years | 100.0% | 13.7% | 104.7% |
| Piotroski F-score | 4 / 9 | 7 / 9 | 8 / 9 |
| Altman Z-score | 61.0 | 16.0 | 15.0 |
| Blended fair value | $286.32 | $366.51 | $2,579.37 |
| Upside / downside | +90% | −14% | +299% |
| Valuation verdict | Undervalued | Fairly valued | Undervalued |

**Category scores (0–100)**

| Category (weight) | NVDA | AMD | MU |
|---|---|---|---|
| Valuation (25%) | 77 | 45 | 100 |
| Profitability (20%) | 86 | 0 | 79 |
| Financial health (15%) | 100 | 100 | 100 |
| Growth (20%) | 50 | 40 | 100 |
| Shareholder returns (5%) | 100 | 50 | 0 |
| Quality (15%) | 75 | 100 | 100 |
| **Overall score** | **78 · Strong** | **52 · Neutral** | **91 · Strong** |

**Interpretation**
- **Micron** ranks first, but its numbers sit at the peak of the memory cycle: EPS rose almost tenfold in a year and the company made a loss three years ago. Applying normal multiples to peak earnings inflates the fair value (+299%). This is the classic "value trap" of cyclical stocks: a low P/E when profits are at their highest.
- **Nvidia** combines very high margins and returns on capital with a P/E far below both the sector benchmark and its own 4-year average, because profits grew faster than the share price. Its Piotroski score is only 4/9 because the test measures improvement, and FY0 was slightly less exceptional than the year before.
- **AMD** looks expensive on reported earnings (P/E 92x) because acquisition-related amortisation depresses its net income; on analysts' adjusted forward earnings its P/E is 24x.
- All three are financially very safe (net cash, Altman Z far above 2.99).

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

## Excel skills used
| Area | Functions and techniques |
|---|---|
| Lookups | `INDEX`/`MATCH` on a composite key built with `&` (`ticker&"\|"&item`), mixed references so one formula fills whole blocks, `CHOOSE` to pick a company block |
| Logic | nested `IF`, `AND`/`OR`, `ISNUMBER` and `IFERROR` to handle missing and not-meaningful values |
| Statistics and aggregation | `MEDIAN`, `AVERAGE`, `AVERAGEIF`, `COUNTIF`, `SUMPRODUCT` for weighted scores |
| Finance | P/E, PEG, EV multiples, ROIC, CAGR, net debt, Piotroski F-score, Altman Z-score, relative valuation with the EV-to-equity bridge |
| Presentation | conditional formatting (text rules and icon sets), custom number formats, dynamic titles and labels, dropdowns with data validation |
| Report | selector-driven dashboard, dynamic charts from helper ranges, print area and page setup for PDF export |
| Model design | named ranges, inputs separated from calculations, settings sheet for every assumption, notes next to each metric |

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

## Tools
Microsoft Excel (formulas only, no macros) · Python (`yfinance`, `pandas`) for the data download.
