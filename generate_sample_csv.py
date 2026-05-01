import csv
import os
import random
from datetime import date, timedelta

path = "data/sample_branch_data.csv"
os.makedirs(os.path.dirname(path), exist_ok=True)
clusters = ["Cluster 1", "Cluster 2", "Cluster 3", "Cluster 4"]
cluster_regions = {
    "Cluster 1": ["Gujranwala", "Sialkot"],
    "Cluster 2": ["Hafizabad", "Mandi Bahauddin"],
    "Cluster 3": ["Narowal", "Pasrur"],
    "Cluster 4": ["Phalia", "Wazirabad"],
}
branch_names = [f"Branch {i:03d}" for i in range(1, 110)]
branch_codes = [f"BR{i:04d}" for i in range(1, 110)]
dates = [date.today() - timedelta(days=i) for i in range(4)]
headers = [
    "Cluster",
    "Region",
    "Branch",
    "Branch Code",
    "Report Date",
    "Report Submitted",
    "ATM Shortage",
    "Cash Counter Shortage",
    "Cash Counter Surplus",
    "Suspense Rollover",
    "Suspense GL",
    "CMD",
    "Account Closure GL",
    "ATM Surplus",
    "Cash in Transit",
    "RTGS",
    "Inward Clearing",
    "Same Day Clearing",
    "Gold Limit",
    "Gold Value",
    "Gold Limit Breach",
    "Cash in Hand",
    "Petty Cash",
    "JazzCash Limit",
    "Adhesive Stamps",
    "Total Closing Cash",
    "Actual Vault Limit / Jubilee",
    "Difference",
    "Remarks",
    "Unauthorized Entries",
    "Vault Opening Time",
    "ATM Replenish",
    "ATM Uptime Percentage",
    "CDM Cash Surplus",
    "CDM Cash Shortage",
    "Security Deposit - KEY LOCKERS",
    "JazzCash Wallet Deceased PO",
    "Cash in Hand - Evening Shift",
]
rows = []
random.seed(42)
for idx, (branch, code) in enumerate(zip(branch_names, branch_codes)):
    cluster = clusters[idx % 4]
    region = cluster_regions[cluster][(idx // 4) % len(cluster_regions[cluster])]
    report_date = random.choice(dates)
    submitted = random.choices(["Yes", "No"], [0.9, 0.1])[0]
    atm_shortage = random.choice([0] * 85 + [100, 200, 300])
    atm_surplus = random.choice([0] * 88 + [50, 100])
    cash_shortage = random.choice([0] * 80 + [50, 100, 150, 200])
    cash_surplus = random.choice([0] * 82 + [50, 100, 150])
    suspense_roll = random.choice([0] * 70 + [5000, 10000, 15000])
    suspense_gl = random.choice([0] * 70 + [10000, 20000, 30000])
    cmd = random.choice([0] * 78 + [5000, 10000, 15000])
    acct_closure = random.choice([0] * 77 + [7000, 12000, 18000])
    cash_in_transit = random.choice([0] * 60 + [5000, 10000, 20000, 30000])
    rtgs = random.choice([0] * 65 + [5000, 10000, 15000])
    inward = random.choice([0] * 70 + [5000, 12000, 18000])
    same_day = random.choice([0] * 72 + [4000, 9000, 14000])
    gold_limit = random.choice([50000, 75000, 100000])
    gold_value = int(gold_limit * random.choice([0.45, 0.65, 0.85, 1.05, 1.2]))
    gold_breach = "Yes" if gold_value > gold_limit else "No"
    jazz_limit = random.choice([20000, 30000, 40000, 50000])
    jazz_deceased = random.choice([0] * 90 + [1000, 5000])
    sec_deposit = random.choice([0] * 85 + [20000, 30000])
    unauthorized = random.choice([0] * 92 + [1, 2, 3])
    atm_uptime = round(random.gauss(98, 2), 1)
    atm_uptime = max(85.0, atm_uptime)
    atm_replenish = random.choices(["On Schedule", "Delayed", "Missed"], [0.8, 0.15, 0.05])[0]
    cash_hand = random.randint(15000, 60000)
    cash_hand_evening = max(0, cash_hand - random.randint(500, 8000))
    total_closing = cash_hand + cash_hand_evening + random.randint(50000, 180000)
    vault_limit = random.randint(300000, 550000)
    difference = total_closing - vault_limit
    petty_cash = random.choice([2000, 2500, 3000, 3500, 4000])
    remarks = "Daily branch report verified"
    if submitted == "No":
        remarks = "Report missing, follow up required"
        difference = ""
        total_closing = ""
        vault_limit = ""
        gold_value = ""
        atm_uptime = ""
        atm_replenish = "Pending"
    else:
        if difference != 0 and random.random() < 0.4:
            remarks = "Verify cash difference with vault team"
        elif unauthorized > 0:
            remarks = "Review unauthorized entry log"
        elif gold_breach == "Yes":
            remarks = "Investigate gold limit breach"
        elif cash_shortage > 0 or cash_surplus > 0:
            remarks = "Cash counter variance requires review"
    row = [
        cluster,
        region,
        branch,
        code,
        report_date.isoformat(),
        submitted,
        atm_shortage,
        cash_shortage,
        cash_surplus,
        suspense_roll,
        suspense_gl,
        cmd,
        acct_closure,
        atm_surplus,
        cash_in_transit,
        rtgs,
        inward,
        same_day,
        gold_limit,
        gold_value,
        gold_breach,
        cash_hand,
        petty_cash,
        jazz_limit,
        random.choice([0, 100, 200, 300, 400]),
        total_closing,
        vault_limit,
        difference,
        remarks,
        unauthorized,
        f"{random.randint(8, 9):02d}:{random.choice([0, 15, 30, 45]):02d}",
        atm_replenish,
        atm_uptime,
        random.choice([0, 50, 100, 150]),
        random.choice([0, 100, 200, 300]),
        sec_deposit,
        jazz_deceased,
        cash_hand_evening,
    ]
    rows.append(row)
with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)
print("generated", path)
