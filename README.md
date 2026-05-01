# Branch Financial Monitoring & Vigilance System

## Description
A Python-based finance operations dashboard inspired by branch-level reporting workflows in microfinance banking. The system validates branch reports, detects financial and operational issues, calculates branch risk levels, and generates structured Excel reports.

## Project Aim
This project provides a realistic branch-level monitoring system for finance and operations teams. It helps monitor daily reports from 109 branches across 4 clusters, detect data completeness gaps, highlight cash/GL/ATM/vault issues, and prepare senior reporting.

## Features
- Branch-level filters for cluster, region, branch, and report date
- KPI overview for reporting completeness, GL exposure, cash variances, and branch risk
- Financial monitoring with Suspense GL, CMD, Account Closure GL, cash clearance, and JazzCash recovery
- Cash & vault checks including vault limit breaches, cash counter surpluses/shortages, and closing cash variances
- ATM & CDM monitoring for replenishment status, uptime, shortages, and surpluses
- Gold limit and JazzCash limit monitoring
- Automated vigilance risk scoring and suggested actions
- Reporting completeness diagnostics by cluster and region
- Generate a structured Excel report with multiple formatted sheets

## Tech Stack
- Python
- Streamlit
- Pandas
- Plotly
- XlsxWriter
- CSV sample dataset

## Dataset Description
The project includes a synthetic dataset of 109 branches across 4 clusters and eight regions:
- Gujranwala
- Sialkot
- Hafizabad
- Mandi Bahauddin
- Narowal
- Pasrur
- Phalia
- Wazirabad

Columns include branch metadata, daily reporting status, GL balances, cash and vault values, ATM/CDM monitoring, gold limits, and risk indicators.

## How It Works
1. Load or generate the sample dataset from `data/sample_branch_data.csv`.
2. Display the dashboard with filters and KPI cards.
3. Run issue detection logic for branches with data variances or missing reports.
4. Show risk levels and suggested actions for operational review.
5. Generate a daily Excel report with multiple formatted worksheets for senior review.

## Issue Detection Logic
The system evaluates each branch for common risk signals:
- Missing daily branch report
- Unauthorized entries
- Suspense GL or CMD balances
- Cash counter shortage or surplus
- ATM uptime below 95%
- Gold limit breaches
- Cash closing variance against vault limits
- Incomplete or missing key fields

## Excel Report Output
The generated Excel report includes these worksheets:
- Executive Summary
- Cluster Summary
- Financial Monitoring
- Cash and Vault Issues
- ATM and CDM Issues
- Gold and Limit Issues
- Risk Alerts
- Missing Reports
- Branch-Level Data

Formatting includes bold headers, frozen top rows, auto column width, and risk conditional formatting for the Risk Alerts sheet.

## How to Run
1. Navigate to the project folder:
   ```bash
   cd "C:\Users\Sumera.Sajid\Documents\branch-financial-monitoring"
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Screenshots
Add dashboard screenshots to the `screenshots/` folder after execution.

## Disclaimer
This project uses synthetic sample data only and does not contain any confidential or real banking data. It is inspired by financial reporting workflows observed during fintech experience.

## CV Description
Built a Python and Streamlit-based branch financial monitoring system to validate daily branch reports, detect cash/GL/ATM/vault issues, calculate branch risk levels, and generate structured Excel reports. Designed based on financial reporting workflows observed during microfinance banking experience.
