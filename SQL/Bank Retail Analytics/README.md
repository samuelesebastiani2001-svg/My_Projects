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


## Project files

**`main.py`: getting to know the bank.** Ten SQL queries on customers (age, gender, region, cards), account growth and loans (status, duration, amount). I used it to understand the data and find the first risk signals: a low balance before the loan and a large loan amount.

**`loan_risk.py`: answering the main question.** It checks whether cards were issued before or after the loan, compares default rates by year and by monthly payment, and builds the 0-3 risk score and the watch list. It also creates the three charts and the Excel report, `loan_risk_report.xlsx`.

**`Database_guide.py`: notes on the database.** It describes each table and its columns, and lists the main totals (clients, accounts, cards, loans, defaults). I used the totals to check my query results.
