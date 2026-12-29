import sqlite3
import pandas as pd
conn = sqlite3.connect("bank.db")
#--------------------------#
# Q1. How big is the bank? Clients, accounts, cards, loans and the total
# amount lent (in Million CZK), all in ONE row.
#--------------------------#
q1 = """
with accounts as (select DISTINCT count(*) as n_accounts from account),
clients as (select distinct count(*) as n_clients from client),
cards as (select distinct count(*) as n_cards from card),
n_loans as (select distinct count(*) as n_loans from loan)

select sum(amount) /1000000 as total_lent_mln, n_accounts, n_clients, n_cards, n_loans  from loan
cross join accounts cross join clients cross join cards cross join n_loans
"""
question_1 = pd.read_sql(q1, conn)
print(f"Q1: {question_1}")
print("----------------------------------------------------------------------")
#--------------------------#
# Q2. Account owners by age band and gender. Age = age at the end of 1998.
# Bands: under 25, 25-39, 40-59, 60+. Columns: age_band, women, men, owners.
#--------------------------#
q2 = """
with age_calc as( select gender, role, 1998 - cast(strftime('%Y', birth_date) as integer) as Age from client as c
join disposition as d on c.client_id = d.client_id)

select 
 case when Age < 25 then '1) under 25' when age <= 39 then '2) 25-39' when age <= 59 then '3) 40-59' else '4) 60+' 
end as age_band, 
sum(case when gender = 'F' then 1 else 0 end) as Female, 
sum(case when gender = 'M' then 1 else 0 end) as Male,
sum(case when role = 'OWNER' then 1 else 0 end) as Owner

from age_calc
where role = 'OWNER'
group by age_band
"""
question_2 = pd.read_sql(q2, conn)
print(f"Q2: {question_2}")
print("----------------------------------------------------------------------")
#--------------------------#
# Q3. For each region: number of accounts, average salary, average
# unemployment, number of loans and loans per 100 accounts.
#--------------------------#
q3 = """
select region, count(a.account_id) as accounts, count(l.loan_id) as loans_emitted, 
round(100.0*count(l.loan_id) / count(a.account_id),2) as "loans_per_100_accounts",
round(avg(avg_salary),2) as avg_salary, 
round(avg(unemployment_pct),2) as avg_unemployment 

from district as d
join account as a on  a.district_id = d.district_id
left join loan as l on l.account_id = a.account_id

group by region
order by loans_per_100_accounts desc
"""
question_3 = pd.read_sql(q3,conn)
print(f"Q3: {question_3}")
print("----------------------------------------------------------------------")
#--------------------------#
# Q4. New accounts opened per year, and the running total of accounts.
#--------------------------#
q4 = """with counts as (select strftime('%Y', opened_date) as year, count(*) as n_accounts from account
group by year)
select year, n_accounts, sum(n_accounts) over (order by year) as running_total 
from counts 
order by year"""
question_4 = pd.read_sql(q4, conn)
print(f"Q4: {question_4}")
print("----------------------------------------------------------------------")
#--------------------------#
# Q5. For each age band of the owners: how many owners, how many have a
# junior / classic / gold card, and the % with any card.
# --------------------------#
q5 = """with age_band as (select client_id, 1998 - strftime('%Y', birth_date) as age from client)

select case when age < 25 then '1) under 25' when age <= 39 then '2) 25-39'
when age <= 59 then '3) 40-59' else '4) 60+' end as age_group, 

sum(case when d.role = 'OWNER' then 1 else 0 end) as Owners,
sum(case when c.card_type = 'gold' then 1 else 0 end) as GOLD,
sum(case when c.card_type = 'classic' then 1 else 0 end) as CLASSIC,
sum(case when c.card_type = 'junior' then 1 else 0 end) as JUNIOR,

round(100.0*count(c.card_type) / count(d.role),2) as pct_with_card
from age_band as ab
 join disposition as d on d.client_id = ab.client_id
left join card as c on c.disp_id = d.disp_id
where d.role = 'OWNER'
 group by age_group

"""
question_5 = pd.read_sql(q5,conn)
print(f"Q5: {question_5}")
print("----------------------------------------------------------------------")
# --------------------------#
# Q6. Loans by status (A, B, C, D): number of loans, total amount in
# million CZK, and % of all loans.
# --------------------------#
q6 = """with sum_loans as (select sum(amount) as total_amount, count(*) as total_loans from loan)

select status, status_desc, count(*) as n_loans, round(100.0*count(*) / total_loans,2) as n_loans_pct, round(sum(amount)/1000000,3) as amount_mln,
round(100.0*sum(amount)/ total_amount,2) as amount_pct
from loan 
cross join sum_loans
group by status
"""
question_6 = pd.read_sql(q6, conn)
print(f"Q6: {question_6}")
print("----------------------------------------------------------------------")
# --------------------------#
# Q7. Default rate (%) by loan duration (12, 24, ... 60 months).
# --------------------------#
q7 = """select duration_months,  count(*) as n_loans, sum(is_default) as n_default, round(100.0*avg(is_default),2) as pct_default from loan
group by duration_months"""
question_7 = pd.read_sql(q7, conn)
print(f"Q7: {question_7}")
print("----------------------------------------------------------------------")
# --------------------------#
# Q8. Default rate (%) by card type of the account owner
# (junior, classic, gold, or no card).
# --------------------------#
q8 = """
select coalesce(card_type, 'no card') as card_type, count(*) as n_loans, sum(is_default) as n_defaults, round(100.0 * sum(is_default) / count(*),2) as pct_default
from loan as l
join disposition as d on l.account_id = d.account_id
left join card as c on c.disp_id = d.disp_id
where d.role = 'OWNER'
group by card_type
"""
question_8 = pd.read_sql(q8, conn)
print(f"Q8: {question_8}")
print("----------------------------------------------------------------------")
# --------------------------#
# Q9. For every loan, find the lowest month-end balance in the 6 months
# BEFORE the loan. Compare the default rate of loans whose balance went
# below 5,000 CZK with the others.
# --------------------------#
q9 = """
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
question_9 = pd.read_sql(q9, conn)
print(f"Q9: {question_9}")
print("----------------------------------------------------------------------")

# --------------------------#
# Q10. Split the loans into 4 equal groups by amount (quartiles). For each
# group: number of loans, smallest and largest amount, default rate.
# --------------------------#
q10 = """
with q4 as (select is_default, amount, ntile(4) over (order by amount) as quartiles from loan)
select quartiles, count(*) as n_loans, min(amount) as min_loan, max(amount) as max_loan,
round(100.0*sum(is_default)/count(*),2) as default_rate_pct
from q4
group by quartiles 
order by quartiles
"""
question_10 = pd.read_sql(q10, conn)
print(f"Q10: {question_10}")
print("----------------------------------------------------------------------")




