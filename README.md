# Loan Risk at a Retail Bank: SQL Analysis

**Which loans risk not being repaid, and could the bank have noticed earlier?**

I analysed 682 loans from a Czech retail bank (1993-1998) with SQL. Three facts known before or at the time of the loan already separate safer loans from riskier ones: a low account balance, a heavy monthly payment and a large amount. Combined into a simple 0-3 score, they split the loans into groups whose default rate goes from **4% to 65%**.

![Default rate by risk score](risk_score.png)

**Tools:** SQLite, Python (`pandas`, `matplotlib`), Excel export

## Key findings

Overall, 76 of the 682 loans (11.1%) defaulted. A loan counts as a default if it ended without being repaid, or if it is still running and in debt.

**1. A low balance before the loan is the strongest single signal.** When the lowest month-end balance in the 6 months before the loan was below 5,000 CZK, 38.5% of loans defaulted, against 6.7% of the others.

![Default rate by balance before the loan](balance_group.png)

**2. Heavy payments go with more defaults.** When the monthly payment was 20% or more of the average money coming into the account, 23.9% of loans defaulted, against 5.1% when it was under 10%.

![Default rate by payment as a share of money in](payment_to_earnings.png)

**3. The largest loans are riskier.** The top quarter by amount (212,400 CZK and above) defaulted 20.0% of the time, against 7.6-9.4% for the other three quarters.

**4. The signals add up.** The score gives one point for each signal above:

| Score | Loans | Defaults | Default rate |
|---|---|---|---|
| 0 | 375 | 15 | 4.0% |
| 1 | 209 | 26 | 12.4% |
| 2 | 78 | 22 | 28.2% |
| 3 | 20 | 13 | 65.0% |

Loans scoring 2 or 3 are 14% of all loans but 46% of all defaults.

## Recommendation

Review applications that score 2 or 3 more closely before granting the loan, for example by asking for a guarantee or offering a smaller amount.

For loans already running, the analysis also produces a **watch list**: 6 loans still in good standing whose December 1998 balance covers fewer than 3 monthly payments.

## Limits

- **Small numbers.** There are only 76 defaults, and only 20 loans have a score of 3, so the 65% is a rough estimate.
- **Not tested on new loans.** I chose the thresholds using the same loans I measured them on. The score would need testing on other data before real use.
- **Association, not causation.** A low balance goes together with default. The data does not show that it causes it.
- **Recent loans look safer than they are.** Only 2.5% of the 1998 loans had defaulted, but none of them had ended when the data stops.
- **Old data from one bank.** Czech banking in the 1990s is not banking today.

**A signal I rejected:** at first, account owners with a card seemed much safer. Checking the dates showed that 134 of the 170 cards were issued *after* the loan, so card ownership is not used in the score.

## The questions

[`main.py`](main.py) introduces the bank, its customers and the first risk signals:

| # | Question | Main SQL used |
|---|---|---|
| 1 | How big is the bank? | CTEs, `CROSS JOIN` |
| 2 | Account owners by age band and gender | `strftime`, `CASE` |
| 3 | Accounts, salaries, unemployment and loans by region | `LEFT JOIN`, `GROUP BY` |
| 4 | New accounts per year and running total | window `SUM() OVER` |
| 5 | Card ownership by age band | conditional counts |
| 6 | Loans by status | CTE for the totals |
| 7 | Default rate by loan duration | average of a 0/1 column |
| 8 | Default rate by card type | `LEFT JOIN`, `COALESCE` |
| 9 | Lowest balance before the loan and default | join on a range of months |
| 10 | Default rate by loan amount quartile | `NTILE` |

[`loan_risk.py`](loan_risk.py) answers the main question and creates the charts and the Excel report:

| # | Question | Main SQL used |
|---|---|---|
| 11 | Which running loans need watching? | join, filter on a ratio |
| 12 | Was the card issued before or after the loan? | date comparison in `CASE` |
| 13 | Default rate by year granted | cohort analysis |
| 14 | Payment as a share of money coming in | CTE, `AVG` over a range of months |
| 15 | Risk score from 0 to 3 | two CTEs, sum of `CASE` |

## How to run

From inside the project folder:

```bash
pip install pandas matplotlib openpyxl
python main.py
python loan_risk.py
```

`loan_risk.py` saves the three charts and `loan_risk_report.xlsx`.

## Data

The source is the public **Berka dataset** (PKDD'99 Discovery Challenge): anonymised data from a Czech bank. `bank.db` is a prepared version that I used as the starting point: dates are standardised, labels are in English, and transactions are summarised by account and month. Amounts are in Czech koruna (CZK).

| Table | One row per | Rows |
|---|---|---|
| `client` | client | 5,369 |
| `account` | account | 4,500 |
| `disposition` | link between a client and an account (owner or user) | 5,369 |
| `card` | card | 892 |
| `loan` | loan | 682 |
| `district` | district, with region, salary and unemployment | 77 |
| `account_month` | account and month, with money in, money out and end balance | 185,057 |

The columns are described in [`Database_guide.py`](Database_guide.py).
