import csv
import os
import random
from datetime import date, timedelta

path = 'data/sample_branch_data.csv'
os.makedirs(os.path.dirname(path), exist_ok=True)

clusters = ['Cluster 1', 'Cluster 2', 'Cluster 3', 'Cluster 4']
cluster_regions = {
    'Cluster 1': ['Gujranwala', 'Sialkot'],
    'Cluster 2': ['Hafizabad', 'Mandi Bahauddin'],
    'Cluster 3': ['Narowal', 'Pasrur'],
    'Cluster 4': ['Phalia', 'Wazirabad'],
}
branch_names = [f'Branch {i:03d}' for i in range(1, 110)]
branch_codes = [f'BR{i:04d}' for i in range(1, 110)]
report_dates = [date.today() - timedelta(days=i) for i in range(4)]

headers = [
    'Cluster', 'Region', 'Branch', 'Branch Code', 'Report Date', 'Report Submitted', 'ATM Shortage',
    'Cash Counter Shortage', 'Cash Counter Surplus', 'Suspense Rollover', 'Suspense GL', 'CMD',
    'Account Closure GL', 'ATM Surplus', 'Cash in Transit', 'RTGS', 'Inward Clearing', 'Same Day Clearing',
    'Gold Limit', 'Gold Value', 'Gold Limit Breach', 'Cash in Hand', 'Petty Cash', 'JazzCash Limit',
    'Adhesive Stamps', 'Total Closing Cash', 'Actual Vault Limit / Jubilee', 'Difference', 'Remarks',
    'Unauthorized Entries', 'Vault Opening Time', 'ATM Replenish', 'ATM Uptime Percentage', 'CDM Cash Surplus',
    'CDM Cash Shortage', 'Security Deposit - KEY LOCKERS', 'JazzCash Wallet Deceased PO', 'Cash in Hand - Evening Shift',
]
rows = []
random.seed(42)
for idx, (branch, code) in enumerate(zip(branch_names, branch_codes)):
    cluster = clusters[idx % len(clusters)]
    region = cluster_regions[cluster][(idx // len(clusters)) % len(cluster_regions[cluster])]
    report_date = report_dates[idx % len(report_dates)].isoformat()
    report_submitted = 'No' if idx % 10 == 0 else 'Yes'
    atm_shortage = 100 if idx % 9 == 0 else 0
    atm_surplus = 50 if idx % 11 == 0 else 0
    cash_counter_shortage = 50 if idx % 7 == 0 else 0
    cash_counter_surplus = 60 if idx % 13 == 0 else 0
    suspense_rollover = 5000 if idx % 15 == 0 else 0
    suspense_gl = 10000 if idx % 13 == 0 else 0
    cmd = 8000 if idx % 12 == 0 else 0
    account_closure_gl = 12000 if idx % 17 == 0 else 0
    cash_in_transit = 10000 if idx % 8 == 0 else 0
    rtgs = 5000 if idx % 6 == 0 else 0
    inward_clearing = 8000 if idx % 5 == 0 else 0
    same_day_clearing = 6000 if idx % 14 == 0 else 0
    gold_limit = 75000 if idx % 4 == 0 else 50000
    gold_value = int(gold_limit * 1.1) if idx % 20 == 0 else int(gold_limit * 0.82)
    gold_breach = 'Yes' if gold_value > gold_limit else 'No'
    cash_in_hand = 18000 + (idx % 10) * 2500
    petty_cash = 2500
    jazzcash_limit = '' if idx % 37 == 0 else 30000
    adhesive_stamps = 200
    total_closing_cash = 220000 + (idx % 7) * 5000
    actual_vault_limit = 230000 + (idx % 9) * 4000
    difference = total_closing_cash - actual_vault_limit
    unauthorized_entries = 1 if idx % 23 == 0 else 0
    vault_opening_time = '08:30' if idx % 3 == 0 else '09:15'
    atm_replenish = 'Missed' if idx % 19 == 0 else ('Delayed' if idx % 11 == 0 else 'On Schedule')
    atm_uptime_percentage = 93.2 if idx % 13 == 0 else 98.6
    cdm_cash_surplus = 50 if idx % 16 == 0 else 0
    cdm_cash_shortage = 100 if idx % 18 == 0 else 0
    security_deposit = 20000 if idx % 19 == 0 else 0
    jazzcash_wallet_deceased_po = 2000 if idx % 27 == 0 else 0
    cash_in_hand_evening = max(0, cash_in_hand - 2500)
    remarks = 'Report missing, follow up required' if report_submitted == 'No' else 'Daily branch report verified'
    if report_submitted == 'No':
        total_closing_cash = ''
        actual_vault_limit = ''
        difference = ''
        gold_value = ''
        atm_uptime_percentage = ''
        atm_replenish = 'Pending'

    rows.append([
        cluster, region, branch, code, report_date, report_submitted, atm_shortage,
        cash_counter_shortage, cash_counter_surplus, suspense_rollover, suspense_gl, cmd,
        account_closure_gl, atm_surplus, cash_in_transit, rtgs, inward_clearing, same_day_clearing,
        gold_limit, gold_value, gold_breach, cash_in_hand, petty_cash, jazzcash_limit,
        adhesive_stamps, total_closing_cash, actual_vault_limit, difference, remarks,
        unauthorized_entries, vault_opening_time, atm_replenish, atm_uptime_percentage,
        cdm_cash_surplus, cdm_cash_shortage, security_deposit, jazzcash_wallet_deceased_po,
        cash_in_hand_evening,
    ])

with open(path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

print('generated', path)