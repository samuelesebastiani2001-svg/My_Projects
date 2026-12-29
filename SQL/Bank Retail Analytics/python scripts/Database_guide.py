# how the Database is built:
#-----------------------------#
# account: one row = one account
# - Account_id: id of the bank account
# - District_id: id of the location where the account was created
# - Statement_frequency: how frequent each statement is sent to the user
# - Opened date: when the account was opened
#-----------------------------#
#-----------------------------#
# account_month: one row = one month for each account
# - account_id
# - month: YYYY-MM when an operation was done
# - money_in: how much money was added in that month
# - money_out: how much money was taken in that month
# - n_transactions: how many transactions done in a month
# - end balance: the month-end balance of that account_id
#-----------------------------#
#-----------------------------#
# card: one row = one card
# - card_id: the ID of a card
# - disp_id: serial number of authorization for a specific account
# - card_type: classic/junior/gold
# - issued_date: date of issuing a card.
#-----------------------------#
#-----------------------------#
# client: one row = one client (person)
# - client_id: different from account_id: a client can own multiple accounts.
# - Gender
# - birth_date: of the client
# - district_id: location (district) of the client
#-----------------------------#
#-----------------------------#
# disposition: one row = one disposition for each client/account pair
# - disp_id: authorization number that assigns an account to an owner
# - client_id: client assigned to the account
# - account_id: account assigned to that client
# - role: Owner/User
#-----------------------------#
#-----------------------------#
# district: one row = one different district
# - district_id
# - district_name
# - region
# - population
# - avg_salary
# - unemployment_pct
#-----------------------------#
#-----------------------------#
# loan: one row = one different loan.
# - loan_id: identification number of that loan
# - account_id related to that loan
# - granted date: beginning of loan
# - amount
# - duration_months
# - monthly payment
# - status: A/B/C/D related to status_desc
# - status_desc: A = finished and paid, B = finished and not paid, C = running, OK, D = running, in debt
# - is_default: 1 if yes, 0 if no.


# SUMS:
# total clients: 5369
# total accounts: 4500
# total dispositions: 5369 (one per client)
# total owners: 4500
# users = 5369 - 4500 = 869
# cards: 892
# loans emitted: 682
# number of defaults: 76

