"""
get_fundamentals.py
Downloads the data for a fundamental-analysis scorecard from Yahoo Finance
and writes fundamentals_data.xlsx (paste its sheets into the Excel model).

Usage:   python get_fundamentals.py                 (NVDA AMD MU)
         python get_fundamentals.py AAPL MSFT GOOGL  (any 3 tickers)
Needs:   pip install yfinance pandas openpyxl

Output sheets
  Data    one row per ticker and item: TTM, FY0 (latest fiscal year) ... FY-3
          Key column = TICKER|Item, used by the Excel lookups
  Prices  monthly closing prices, last 5 years
  Log     what was found / missing
Units: $ millions, except per-share items ($), share counts (millions) and ratios.
"""

import sys
from datetime import date

import pandas as pd
import yfinance as yf

TICKERS = [t.upper() for t in sys.argv[1:]] or ["NVDA", "AMD", "MU"]
OUT = "fundamentals_data.xlsx"
M = 1e6
log = []

# item name in Excel  ->  (statement, list of possible Yahoo row names, scale)
ITEMS = {
    # income statement (flows: TTM = sum of last 4 quarters)
    "Revenue":              ("is", ["Total Revenue", "Operating Revenue"], M),
    "Gross profit":         ("is", ["Gross Profit"], M),
    "Operating income":     ("is", ["Operating Income", "EBIT"], M),
    "EBITDA":               ("is", ["EBITDA", "Normalized EBITDA"], M),
    "Net income":           ("is", ["Net Income", "Net Income Common Stockholders"], M),
    "Diluted EPS":          ("is", ["Diluted EPS"], 1),
    "Interest expense":     ("is", ["Interest Expense", "Interest Expense Non Operating"], M),
    "Pretax income":        ("is", ["Pretax Income"], M),
    "Tax provision":        ("is", ["Tax Provision"], M),
    "R&D":                  ("is", ["Research And Development"], M),
    # balance sheet (stocks: TTM = latest quarter)
    "Total assets":         ("bs", ["Total Assets"], M),
    "Total liabilities":    ("bs", ["Total Liabilities Net Minority Interest"], M),
    "Shareholders equity":  ("bs", ["Stockholders Equity", "Common Stock Equity"], M),
    "Total debt":           ("bs", ["Total Debt"], M),
    "Cash & ST investments": ("bs", ["Cash Cash Equivalents And Short Term Investments",
                                     "Cash And Cash Equivalents"], M),
    "Current assets":       ("bs", ["Current Assets"], M),
    "Current liabilities":  ("bs", ["Current Liabilities"], M),
    "Inventory":            ("bs", ["Inventory"], M),
    "Retained earnings":    ("bs", ["Retained Earnings"], M),
    "Shares outstanding":   ("bs", ["Ordinary Shares Number", "Share Issued"], M),
    # cash flow statement (flows)
    "Operating cash flow":  ("cf", ["Operating Cash Flow"], M),
    "Capex":                ("cf", ["Capital Expenditure"], M),          # negative = cash out
    "Free cash flow":       ("cf", ["Free Cash Flow"], M),
    "Dividends paid":       ("cf", ["Cash Dividends Paid", "Common Stock Dividend Paid"], M),
    "Share buybacks":       ("cf", ["Repurchase Of Capital Stock", "Common Stock Payments"], M),
    "D&A":                  ("cf", ["Depreciation And Amortization",
                                    "Depreciation Amortization Depletion"], M),
    "Stock-based compensation": ("cf", ["Stock Based Compensation"], M),
}
COLS = ["TTM", "FY0", "FY-1", "FY-2", "FY-3"]


def pick(df, names):
    """First matching row of a statement as a Series (columns = period dates, newest first)."""
    if df is None or df.empty:
        return None
    for n in names:
        if n in df.index:
            return df.loc[n].sort_index(ascending=False)
    return None


def nz(x):
    return None if x is None or pd.isna(x) else float(x)


rows, prices = [], {}
for tk in TICKERS:
    print(f"Downloading {tk}...")
    t = yf.Ticker(tk)
    info = t.info or {}
    st = {"is": (t.income_stmt, t.quarterly_income_stmt),
          "bs": (t.balance_sheet, t.quarterly_balance_sheet),
          "cf": (t.cashflow, t.quarterly_cashflow)}

    annual_dates = sorted(t.income_stmt.columns, reverse=True)[:4] if not t.income_stmt.empty else []

    def add(item, unit, values):
        rows.append([f"{tk}|{item}", tk, item, unit] + list(values) + [None] * (5 - len(values)))

    # fiscal-year end dates (TTM column = date of the latest quarter)
    q_dates = sorted(t.quarterly_income_stmt.columns, reverse=True) if not t.quarterly_income_stmt.empty else []
    add("Period end", "date", [q_dates[0].date() if q_dates else None] +
        [d.date() for d in annual_dates])

    for item, (kind, names, scale) in ITEMS.items():
        annual, quarterly = st[kind]
        a = pick(annual, names)
        q = pick(quarterly, names)
        vals = []
        # TTM
        ttm = None
        if q is not None:
            q = q.dropna()
            if kind == "bs" and len(q) >= 1:
                ttm = q.iloc[0]
            elif kind != "bs" and len(q) >= 4:
                ttm = q.iloc[:4].sum()
        if ttm is None and a is not None and len(a.dropna()):
            ttm = a.dropna().iloc[0]                     # fallback: latest fiscal year
            log.append(f"{tk} {item}: TTM not available, used latest fiscal year")
        vals.append(nz(ttm / scale) if ttm is not None else None)
        # fiscal years
        for d in annual_dates:
            v = a.get(d) if a is not None else None
            vals.append(nz(v / scale) if v is not None and not pd.isna(v) else None)
        if a is None and q is None:
            log.append(f"{tk} {item}: not found")
        unit = "$" if item == "Diluted EPS" else ("m shares" if item == "Shares outstanding" else "$m")
        add(item, unit, vals)

    # price at each fiscal-year end (for historical multiples)
    hist = t.history(period="6y", interval="1d", auto_adjust=False)["Close"]
    hist.index = hist.index.tz_localize(None)
    fy_px = []
    for d in annual_dates:
        s = hist[hist.index <= pd.Timestamp(d)]
        fy_px.append(float(s.iloc[-1]) if len(s) else None)
    add("Price at period end", "$", [float(hist.iloc[-1])] + fy_px)

    # market data (single values, in the TTM column)
    mkt = {
        "Price": (info.get("currentPrice") or info.get("regularMarketPrice") or float(hist.iloc[-1]), "$"),
        "Market cap": ((info.get("marketCap") or 0) / M or None, "$m"),
        "Beta": (info.get("beta"), "x"),
        "Forward EPS": (info.get("forwardEps"), "$"),
        "Dividend per share": (info.get("dividendRate") or 0, "$"),
        "52-week high": (info.get("fiftyTwoWeekHigh"), "$"),
        "52-week low": (info.get("fiftyTwoWeekLow"), "$"),
        "Analyst target price": (info.get("targetMeanPrice"), "$"),
    }
    for item, (v, unit) in mkt.items():
        add(item, unit, [nz(v)])
    for item in ("longName", "sector", "industry", "currency"):
        rows.append([f"{tk}|{item}", tk, item, "text", info.get(item), None, None, None, None])

    m = hist.resample("ME").last().tail(61)
    prices[tk] = m
    print(f"  {info.get('longName', tk)}: {len(annual_dates)} fiscal years, "
          f"{len(q_dates)} quarters, price {mkt['Price'][0]}")

data = pd.DataFrame(rows, columns=["Key", "Ticker", "Item", "Unit"] + COLS)
px = pd.DataFrame(prices)
px.index = px.index.normalize()
px.index.name = "Month end"

with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
    data.to_excel(xw, sheet_name="Data", index=False)
    px.round(2).to_excel(xw, sheet_name="Prices")
    pd.DataFrame({"Log": log or ["all items found"],
                  }).to_excel(xw, sheet_name="Log", index=False)
    for ws in xw.book.worksheets:
        ws.freeze_panes = "B2"
        for col, w in zip("ABCDEFGHI", [30, 8, 26, 10, 14, 14, 14, 14, 14]):
            ws.column_dimensions[col].width = w

print("\n".join(log) if log else "All items found.")
print(f"Saved {OUT}  ({date.today()})")
