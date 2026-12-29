import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("bank.db")

balance_group_query = """
with min_endbalance as (select am.account_id, month, min(end_balance) as min_balance, loan_id 
from account_month as am 
join loan as l on l.account_id = am.account_id and 
am.month between strftime('%Y-%m', date(l.granted_date, '-6 months')) and 
strftime('%Y-%m', date(l.granted_date, '-1 months'))
group by l.loan_id)

select case when min_balance < 5000 then 'under_5000' else 'over_5000' end as balance_group,
count(*) as n_loans, sum(is_default) as n_def, round(100.0*sum(is_default) / count(*), 2) as def_rate_pct
from loan as l
join min_endbalance as meb on meb.loan_id = l.loan_id
group by balance_group
"""
balance_group = pd.read_sql(balance_group_query, conn)

watch_list_query = """
select month, loan_id, am.account_id, end_balance, monthly_payment,
round(end_balance / monthly_payment,2) as payments_covered
from loan as l 
join account_month as am on am.account_id = l.account_id
where status = 'C' and month = '1998-12' and end_balance < 3*monthly_payment
order by payments_covered
"""
watch_list = pd.read_sql(watch_list_query, conn)
print("\nAccounts with a warning sign: end balance below 3x their monthly payment")
print(watch_list.to_string(index=False))
print("----------------------------------------------------------------------")

card_timing_query = """select case when c.issued_date < l.granted_date then 'card_before_loan' when c.issued_date > l.granted_date then 'card_after_loan' else 'no_card' end as issuance,
count(*) as n_loans, sum(is_default) as defaults, round(100.0* sum(is_default)/ count(*) ,2) as default_rate
from loan as l
join disposition as d on l.account_id = d.account_id
left join card as c on c.disp_id = d.disp_id
where role = 'OWNER'
group by issuance
"""
card_timing = pd.read_sql(card_timing_query, conn)
print("\n Default rate by card timing: before the loan, after the loan or no card")
print(card_timing.to_string(index=False))
print("----------------------------------------------------------------------")

default_by_year_query = """
select strftime('%Y', granted_date) as emitted_year,
count(*) as n_loans, sum(is_default) as n_defaults, round(100.0*sum(is_default) / count(*),2) as default_rate,
sum(case when status = 'A' or status = 'B' then 1 else 0 end) as loans_ended
from loan 
group by emitted_year
order by emitted_year
"""
default_by_year = pd.read_sql(default_by_year_query, conn)
print("\n Amount of loans, defaults, default rate and loans ended for every year")
print(default_by_year.to_string(index=False))
print("----------------------------------------------------------------------")

payment_to_earnings_query = """
with payment_earnings as (select l.account_id, l.is_default, loan_id, round(avg(money_in),2) as avg_earnings, monthly_payment, 
100.0*monthly_payment / avg(money_in) as payment_rate
from loan as l 
join account_month as am on l.account_id = am.account_id and 
month between strftime('%Y-%m', date(granted_date, '-6 months'))
and strftime('%Y-%m', date(granted_date, '-1 months'))
group by l.account_id)

select
case when payment_rate < 10 then '1) under 10%' when payment_rate < 20 then '2) 10-20%' else '3) over 20%' end as payment_to_earnings_rate,
count(*) as n_loans, sum(is_default) as n_defaults, round(100.0*sum(is_default)/count(*),2) as default_rate
from payment_earnings
group by payment_to_earnings_rate
"""
payment_to_earnings = pd.read_sql(payment_to_earnings_query, conn)
print("\n grouped the accounts that have a loan based on monthly payment / average money in 6 months before the loan")
print(payment_to_earnings.to_string(index=False))
print("----------------------------------------------------------------------")


risk_score_query = """
with risk_scoring_db as (select l.account_id, l.loan_id, granted_date, amount, 
monthly_payment, month, money_in, min(end_balance) as min_balance,
100.0*monthly_payment / avg(money_in) as payment_rate, 
is_default
from loan as l 
join account_month as am on l.account_id = am.account_id and 
month between strftime('%Y-%m', granted_date, '-6 months') and  strftime('%Y-%m', granted_date, '-1 months')
group by l.account_id),

rating_db as (select account_id, loan_id, is_default,
(case when min_balance < 5000 then 1 else 0 end  + 
case when payment_rate >= 20 then 1 else 0 end + 
case when amount >= 212400 then 1 else 0 end) as rating
from risk_scoring_db)

select rating,  count(*) as n_loans, sum(is_default) as n_defaults, round(100.0*sum(is_default) / count(*),2) as default_rate
from rating_db
group by rating"""
risk_score = pd.read_sql(risk_score_query, conn)
print("\n grouped the accounts based on a 0-3 rating (0 = safe, 3 = dangerous). the 3 tests are: "
      "\n 1) Less than 5k end_balance 6 months before the loan was granted, "
      "\n 2) Payment / Earning rate is 20% or higher, "
      "\n 3) Loan amount at least greater than 212.400 ")
print(risk_score.to_string(index=False))
print("----------------------------------------------------------------------")

# --- CHARTS ---
ax = balance_group.plot(kind="bar", x="balance_group", y = "def_rate_pct", rot=0, legend=False)
ax.bar_label(ax.containers[0], fmt="%.1f%%")
ax.set_title("low balance results in higher default rate")
ax.set_xlabel("Lowest month-end balance in the 6 months before the loan (CZK)")
ax.set_ylabel("default rate (%)")
plt.tight_layout()
plt.savefig("balance_group.png", dpi=150)
plt.close()

ax = payment_to_earnings.plot(kind="bar", x="payment_to_earnings_rate", y = "default_rate", rot=0, legend=False)
ax.bar_label(ax.containers[0], fmt="%.1f%%")
ax.set_title("high payment/earnings = higher default rate")
ax.set_xlabel("payment to earnings rate (in % of earnings)")
ax.set_ylabel("default rate (%)")
plt.tight_layout()
plt.savefig("payment_to_earnings.png", dpi=150)
plt.close()

ax = risk_score.plot(kind="bar", x="rating", y="default_rate", rot=0, legend=False)
ax.bar_label(ax.containers[0], fmt="%.1f%%")
ax.set_title("Default rate rises with each risk signal")
ax.set_xlabel("Risk score (number of signals)")
ax.set_ylabel("Default rate (%)")
plt.tight_layout()
plt.savefig("risk_score.png", dpi=150)
plt.close()

with pd.ExcelWriter("loan_risk_report.xlsx") as writer:
      watch_list.to_excel(writer, sheet_name="Watch List", index=False)
      card_timing.to_excel(writer, sheet_name="Card Timing", index=False)
      default_by_year.to_excel(writer, sheet_name="Defaults by year", index=False)
      payment_to_earnings.to_excel(writer, sheet_name="payment to earnings rate", index=False)
      risk_score.to_excel(writer, sheet_name="risk_scoring", index=False)


conn.close()
