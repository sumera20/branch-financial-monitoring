import io
import os
from datetime import date, timedelta

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "sample_branch_data.csv")
OUTPUTS_DIR = os.path.join("outputs", "generated_reports")

IMPORTANT_FIELDS = [
    "Report Submitted",
    "ATM Shortage",
    "Cash Counter Shortage",
    "Suspense GL",
    "CMD",
    "Account Closure GL",
    "Cash in Transit",
    "RTGS",
    "Inward Clearing",
    "Same Day Clearing",
    "Gold Limit",
    "Gold Value",
    "Gold Limit Breach",
    "Cash in Hand",
    "Total Closing Cash",
    "Actual Vault Limit / Jubilee",
    "Difference",
    "Unauthorized Entries",
    "ATM Uptime Percentage",
]


def generate_sample_data(path: str) -> pd.DataFrame:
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
    report_dates = [date.today() - timedelta(days=i) for i in range(4)]

    rng = np.random.default_rng(42)
    rows = []

    for idx, (branch, code) in enumerate(zip(branch_names, branch_codes)):
        cluster = clusters[idx % len(clusters)]
        region = cluster_regions[cluster][(idx // len(clusters)) % len(cluster_regions[cluster])]
        report_date = report_dates[rng.integers(0, len(report_dates))]
        report_submitted = rng.choice(["Yes", "No"], p=[0.9, 0.1])

        cash_counter_shortage = int(rng.choice([0] * 80 + [50, 100, 150, 200]))
        cash_counter_surplus = int(rng.choice([0] * 82 + [50, 100, 150]))
        atm_shortage = int(rng.choice([0] * 85 + [100, 200, 300]))
        atm_surplus = int(rng.choice([0] * 88 + [50, 100]))
        suspense_rollover = int(rng.choice([0] * 70 + [5000, 10000, 15000]))
        suspense_gl = int(rng.choice([0] * 70 + [10000, 20000, 30000]))
        cmd = int(rng.choice([0] * 78 + [5000, 10000, 15000]))
        account_closure_gl = int(rng.choice([0] * 77 + [7000, 12000, 18000]))
        atm_replenish = rng.choice(["On Schedule", "Delayed", "Missed"], p=[0.8, 0.15, 0.05])
        atm_uptime = max(round(rng.normal(98, 2), 1), 85.0)

        cdm_cash_shortage = int(rng.choice([0] * 85 + [100, 200, 300]))
        cdm_cash_surplus = int(rng.choice([0] * 86 + [50, 100, 150]))

        cash_in_hand = int(15000 + rng.integers(0, 45000))
        cash_in_hand_evening = max(0, cash_in_hand - int(rng.integers(500, 8000)))
        total_closing_cash = int(cash_in_hand + cash_in_hand_evening + rng.integers(50000, 180000))
        actual_vault_limit = int(300000 + rng.integers(0, 250000))
        difference = total_closing_cash - actual_vault_limit

        petty_cash = int(rng.choice([2000, 2500, 3000, 3500, 4000]))
        cash_in_transit = int(rng.choice([0] * 60 + [5000, 10000, 20000, 30000]))
        rtgs = int(rng.choice([0] * 65 + [5000, 10000, 15000]))
        inward_clearing = int(rng.choice([0] * 70 + [5000, 12000, 18000]))
        same_day_clearing = int(rng.choice([0] * 72 + [4000, 9000, 14000]))

        gold_limit = int(rng.choice([50000, 75000, 100000]))
        gold_value = int(gold_limit * rng.choice([0.45, 0.65, 0.85, 1.05, 1.2]))
        gold_breach = "Yes" if gold_value > gold_limit else "No"

        jazzcash_limit = int(rng.choice([20000, 30000, 40000, 50000]))
        jazzcash_deceased_po = int(rng.choice([0] * 90 + [1000, 5000]))
        security_deposit = int(rng.choice([0] * 85 + [20000, 30000]))
        unauthorized_entries = int(rng.choice([0] * 92 + [1, 2, 3]))

        if report_submitted == "No":
            remarks = "Report missing, follow up required"
            atm_uptime = np.nan
            atm_replenish = "Pending"
            total_closing_cash = np.nan
            actual_vault_limit = np.nan
            difference = np.nan
            gold_value = np.nan
            gold_breach = "No"
            unauthorized_entries = 0
        else:
            if difference != 0:
                remarks = "Verify cash difference with vault team"
            elif unauthorized_entries > 0:
                remarks = "Review unauthorized entry log"
            elif gold_breach == "Yes":
                remarks = "Investigate gold limit breach"
            elif cash_counter_shortage > 0 or cash_counter_surplus > 0:
                remarks = "Cash counter variance requires review"
            else:
                remarks = "Daily branch report verified"

        rows.append(
            {
                "Cluster": cluster,
                "Region": region,
                "Branch": branch,
                "Branch Code": code,
                "Report Date": report_date,
                "Report Submitted": report_submitted,
                "ATM Shortage": atm_shortage,
                "Cash Counter Shortage": cash_counter_shortage,
                "Cash Counter Surplus": cash_counter_surplus,
                "Suspense Rollover": suspense_rollover,
                "Suspense GL": suspense_gl,
                "CMD": cmd,
                "Account Closure GL": account_closure_gl,
                "ATM Surplus": atm_surplus,
                "Cash in Transit": cash_in_transit,
                "RTGS": rtgs,
                "Inward Clearing": inward_clearing,
                "Same Day Clearing": same_day_clearing,
                "Gold Limit": gold_limit,
                "Gold Value": gold_value,
                "Gold Limit Breach": gold_breach,
                "Cash in Hand": cash_in_hand,
                "Petty Cash": petty_cash,
                "JazzCash Limit": jazzcash_limit,
                "Adhesive Stamps": int(rng.choice([0, 100, 200, 300, 400])),
                "Total Closing Cash": total_closing_cash,
                "Actual Vault Limit / Jubilee": actual_vault_limit,
                "Difference": difference,
                "Remarks": remarks,
                "Unauthorized Entries": unauthorized_entries,
                "Vault Opening Time": f"{rng.integers(8, 10):02d}:{rng.choice([0, 15, 30, 45]):02d}",
                "ATM Replenish": atm_replenish,
                "ATM Uptime Percentage": atm_uptime,
                "CDM Cash Surplus": cdm_cash_surplus,
                "CDM Cash Shortage": cdm_cash_shortage,
                "Security Deposit - KEY LOCKERS": security_deposit,
                "JazzCash Wallet Deceased PO": jazzcash_deceased_po,
                "Cash in Hand - Evening Shift": cash_in_hand_evening,
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(path, index=False)
    return df


def load_data() -> pd.DataFrame:
    if not os.path.exists(DATA_FILE):
        df = generate_sample_data(DATA_FILE)
    else:
        df = pd.read_csv(DATA_FILE, parse_dates=["Report Date"])

    df["Report Date"] = pd.to_datetime(df["Report Date"]).dt.date
    return df


def load_uploaded_file(uploaded_file) -> pd.DataFrame:
    df = pd.read_csv(uploaded_file, parse_dates=["Report Date"])
    df["Report Date"] = pd.to_datetime(df["Report Date"]).dt.date
    return df


def any_important_field_missing(row: pd.Series) -> bool:
    for field in IMPORTANT_FIELDS:
        if field not in row:
            continue
        value = row[field]
        if pd.isna(value):
            return True
        if isinstance(value, str) and not value.strip():
            return True
    return False


def calculate_risk_score(df: pd.DataFrame) -> pd.DataFrame:
    scores = []
    levels = []
    actions = []

    for _, row in df.iterrows():
        score = 0
        notes = []

        if row.get("Unauthorized Entries", 0) > 0:
            score += 3
            notes.append("Review unauthorized entries")

        if str(row.get("Gold Limit Breach", "No")).lower() == "yes":
            score += 3
            notes.append("Investigate gold limit breach")

        if pd.notna(row.get("Difference")) and row.get("Difference", 0) != 0:
            score += 2
            notes.append("Verify cash difference")

        if row.get("Suspense GL", 0) > 0:
            score += 2
            notes.append("Check GL outstanding amount")

        if row.get("Cash Counter Shortage", 0) > 0:
            score += 2
            notes.append("Follow up cash counter variance")

        if pd.notna(row.get("ATM Uptime Percentage")) and row.get("ATM Uptime Percentage", 100) < 95:
            score += 1
            notes.append("Review ATM uptime below 95%")

        if str(row.get("Report Submitted", "Yes")).lower() == "no":
            score += 1
            notes.append("Follow up missing report")

        if any_important_field_missing(row):
            score += 1
            notes.append("Check incomplete fields")

        if score == 0:
            level = "Clear"
        elif score <= 2:
            level = "Low"
        elif score <= 5:
            level = "Medium"
        else:
            level = "High"

        scores.append(score)
        levels.append(level)
        actions.append("; ".join(notes) if notes else "No action needed")

    df = df.copy()
    df["Risk Score"] = scores
    df["Risk Level"] = levels
    df["Suggested Action"] = actions
    return df


def calculate_kpis(df: pd.DataFrame) -> dict:
    total_branches = df["Branch"].nunique()
    reports_submitted = int((df["Report Submitted"] == "Yes").sum())
    missing_reports = total_branches - reports_submitted
    completeness = round((reports_submitted / total_branches) * 100, 1) if total_branches else 0

    total_outstanding = int(
        df[["Suspense GL", "CMD", "Account Closure GL", "Cash in Transit", "RTGS"]]
        .fillna(0)
        .sum()
        .sum()
    )

    return {
        "Total Branches": total_branches,
        "Reports Submitted": reports_submitted,
        "Missing Reports": missing_reports,
        "Completeness %": f"{completeness}%",
        "High Risk Branches": int((df["Risk Level"] == "High").sum()),
        "Total Outstanding Amount": f"{total_outstanding:,.0f}",
        "Cash Difference": f"{df['Difference'].fillna(0).abs().sum():,.0f}",
        "Unauthorized Entries": int(df["Unauthorized Entries"].fillna(0).sum()),
    }


def summarize_financial_monitoring(df: pd.DataFrame) -> pd.DataFrame:
    categories = [
        "Suspense GL",
        "CMD",
        "Account Closure GL",
        "Cash in Transit",
        "RTGS",
        "Inward Clearing",
        "Same Day Clearing",
        "JazzCash Wallet Deceased PO",
        "Security Deposit - KEY LOCKERS",
    ]

    rows = []
    for category in categories:
        rows.append(
            {
                "Category": category,
                "Total Amount": df[category].fillna(0).sum(),
                "Branches Affected": int((df[category].fillna(0) > 0).sum()),
            }
        )

    return pd.DataFrame(rows).sort_values("Total Amount", ascending=False)


def summarize_cash_vault_issues(df: pd.DataFrame) -> pd.DataFrame:
    mask = (
        (df["Difference"].fillna(0) != 0)
        | (df["Cash Counter Shortage"].fillna(0) > 0)
        | (df["Cash Counter Surplus"].fillna(0) > 0)
        | (df["Total Closing Cash"].fillna(0) > df["Actual Vault Limit / Jubilee"].fillna(0))
    )

    cols = [
        "Cluster",
        "Region",
        "Branch",
        "Branch Code",
        "Cash Counter Shortage",
        "Cash Counter Surplus",
        "Total Closing Cash",
        "Actual Vault Limit / Jubilee",
        "Difference",
        "Remarks",
    ]

    return df.loc[mask, cols].sort_values("Difference", ascending=False)


def summarize_atm_cdm_issues(df: pd.DataFrame) -> pd.DataFrame:
    mask = (
        (df["ATM Uptime Percentage"].fillna(100) < 95)
        | (df["ATM Shortage"].fillna(0) > 0)
        | (df["ATM Surplus"].fillna(0) > 0)
        | (df["CDM Cash Shortage"].fillna(0) > 0)
        | (df["CDM Cash Surplus"].fillna(0) > 0)
        | (df["ATM Replenish"].astype(str).str.contains("Delayed|Missed|Pending", na=False))
    )

    cols = [
        "Cluster",
        "Region",
        "Branch",
        "Branch Code",
        "ATM Shortage",
        "ATM Surplus",
        "ATM Replenish",
        "ATM Uptime Percentage",
        "CDM Cash Shortage",
        "CDM Cash Surplus",
        "Remarks",
    ]

    return df.loc[mask, cols].sort_values("ATM Uptime Percentage")


def summarize_gold_limit_issues(df: pd.DataFrame) -> pd.DataFrame:
    mask = (
        (df["Gold Value"].fillna(0) > df["Gold Limit"].fillna(0))
        | (df["Gold Limit Breach"].astype(str).str.lower() == "yes")
    )

    cols = [
        "Cluster",
        "Region",
        "Branch",
        "Branch Code",
        "Gold Limit",
        "Gold Value",
        "Gold Limit Breach",
        "JazzCash Limit",
        "Remarks",
    ]

    return df.loc[mask, cols].sort_values("Gold Value", ascending=False)


def completeness_tables(df: pd.DataFrame) -> dict:
    missing_reports = df[df["Report Submitted"].astype(str).str.lower() == "no"]
    incomplete_records = df[df.apply(any_important_field_missing, axis=1)]

    cluster_comp = (
        df.groupby("Cluster")["Report Submitted"]
        .apply(lambda x: round(100 * (x.str.lower() == "yes").sum() / len(x), 1))
        .reset_index(name="Completeness %")
    )

    region_comp = (
        df.groupby("Region")["Report Submitted"]
        .apply(lambda x: round(100 * (x.str.lower() == "yes").sum() / len(x), 1))
        .reset_index(name="Completeness %")
    )

    return {
        "missing_reports": missing_reports,
        "incomplete_records": incomplete_records,
        "cluster_completeness": cluster_comp,
        "region_completeness": region_comp,
    }


def generate_excel_report(df: pd.DataFrame) -> bytes:
    os.makedirs(OUTPUTS_DIR, exist_ok=True)

    financial_summary = summarize_financial_monitoring(df)
    cash_issues = summarize_cash_vault_issues(df)
    atm_issues = summarize_atm_cdm_issues(df)
    gold_issues = summarize_gold_limit_issues(df)
    comp = completeness_tables(df)

    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        pd.DataFrame([calculate_kpis(df)]).to_excel(writer, sheet_name="Executive Summary", index=False)
        financial_summary.to_excel(writer, sheet_name="Financial Monitoring", index=False)
        cash_issues.to_excel(writer, sheet_name="Cash Vault Issues", index=False)
        atm_issues.to_excel(writer, sheet_name="ATM CDM Issues", index=False)
        gold_issues.to_excel(writer, sheet_name="Gold Limit Issues", index=False)
        df.sort_values("Risk Score", ascending=False).to_excel(writer, sheet_name="Risk Alerts", index=False)
        comp["missing_reports"].to_excel(writer, sheet_name="Missing Reports", index=False)
        df.to_excel(writer, sheet_name="Branch Level Data", index=False)

        workbook = writer.book
        header_format = workbook.add_format(
            {"bold": True, "bg_color": "#0b3558", "font_color": "white"}
        )

        for sheet_name in writer.sheets:
            worksheet = writer.sheets[sheet_name]
            worksheet.freeze_panes(1, 0)
            worksheet.set_row(0, None, header_format)

    output.seek(0)
    return output.read()


def apply_filters(df, cluster, region, branch, report_date):
    filtered = df.copy()

    if cluster != "All":
        filtered = filtered[filtered["Cluster"] == cluster]

    if region != "All":
        filtered = filtered[filtered["Region"] == region]

    if branch != "All":
        filtered = filtered[filtered["Branch"] == branch]

    if report_date != "All":
        filtered = filtered[filtered["Report Date"] == report_date]

    return filtered


def style_dashboard():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #eef3f8;
        }

        .main-header {
            background: linear-gradient(90deg, #062b49, #0b3558);
            padding: 24px;
            border-radius: 14px;
            color: white;
            margin-bottom: 20px;
        }

        .main-header h1 {
            margin: 0;
            font-size: 30px;
        }

        .main-header p {
            margin-top: 8px;
            color: #dbeafe;
            font-size: 15px;
        }

        .kpi-card {
            background: white;
            padding: 18px;
            border-radius: 14px;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
            border-left: 5px solid #0e6e55;
            margin-bottom: 12px;
        }

        .kpi-label {
            font-size: 13px;
            color: #475569;
            font-weight: 600;
        }

        .kpi-value {
            font-size: 25px;
            color: #0b3558;
            font-weight: 800;
            margin-top: 6px;
        }

        .section-title {
            color: #0b3558;
            font-size: 21px;
            font-weight: 800;
            margin-top: 12px;
            margin-bottom: 10px;
        }

        .small-note {
            color: #64748b;
            font-size: 13px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label, value):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main():
    st.set_page_config(
        page_title="Branch Financial Monitoring",
        layout="wide",
        page_icon="📊",
    )

    style_dashboard()

    st.markdown(
        """
        <div class="main-header">
            <h1>Daily Branch Financial Monitoring & Vigilance Dashboard</h1>
            <p>Cluster, region, and branch-level monitoring for financial reporting, completeness checks, and operational risk tracking.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.header("Data Input")

        uploaded_file = st.file_uploader(
            "Upload Branch Report CSV",
            type=["csv"],
            help="Upload a branch-level financial report CSV with the same columns as the sample file.",
        )

        if uploaded_file is not None:
            try:
                df = load_uploaded_file(uploaded_file)
                st.success("Uploaded report loaded successfully")
                data_source = "Uploaded CSV"
            except Exception as e:
                st.error(f"Could not read uploaded file: {e}")
                df = load_data()
                data_source = "Default sample data"
        else:
            df = load_data()
            st.info("Using default sample data")
            data_source = "Default sample data"

    df = calculate_risk_score(df)

    clusters = ["All"] + sorted(df["Cluster"].dropna().unique())
    regions = ["All"] + sorted(df["Region"].dropna().unique())
    branches = ["All"] + sorted(df["Branch"].dropna().unique())
    dates = ["All"] + sorted(df["Report Date"].dropna().unique(), reverse=True)

    with st.sidebar:
        st.markdown("---")
        st.header("Filters")

        selected_cluster = st.selectbox("Cluster", clusters)
        selected_region = st.selectbox("Region", regions)
        selected_branch = st.selectbox("Branch", branches)
        selected_date = st.selectbox("Report Date", dates)

        st.markdown("---")
        st.markdown("### Project Context")
        st.write(f"Data source: **{data_source}**")
        st.write("Microfinance branch monitoring")
        st.write("4 clusters")
        st.write("109 branches")
        st.write("Synthetic sample data only")

    filtered_df = apply_filters(
        df,
        selected_cluster,
        selected_region,
        selected_branch,
        selected_date,
    )

    kpis = calculate_kpis(filtered_df)

    kpi_cols = st.columns(4)
    for index, (label, value) in enumerate(kpis.items()):
        with kpi_cols[index % 4]:
            kpi_card(label, value)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
        [
            "Overview",
            "Financial Monitoring",
            "Cash & Vault",
            "ATM & CDM",
            "Risk Alerts",
            "Reports",
        ]
    )

    with tab1:
        st.markdown("<div class='section-title'>Overview</div>", unsafe_allow_html=True)

        risk_counts = (
            filtered_df["Risk Level"]
            .value_counts()
            .rename_axis("Risk Level")
            .reset_index(name="Count")
        )

        col1, col2 = st.columns(2)

        with col1:
            risk_chart = px.bar(
                risk_counts,
                x="Risk Level",
                y="Count",
                color="Risk Level",
                title="Branches by Risk Level",
                color_discrete_map={
                    "High": "#f97316",
                    "Medium": "#fbbf24",
                    "Low": "#38bdf8",
                    "Clear": "#2f855a",
                },
            )
            st.plotly_chart(risk_chart, width="stretch")

        with col2:
            comp = completeness_tables(filtered_df)
            comp_chart = px.bar(
                comp["cluster_completeness"],
                x="Cluster",
                y="Completeness %",
                title="Reporting Completeness by Cluster",
            )
            st.plotly_chart(comp_chart, width="stretch")

        st.markdown("### Branch-Level Data")
        st.dataframe(filtered_df, width="stretch")

    with tab2:
        st.markdown("<div class='section-title'>Outstanding GL Monitoring</div>", unsafe_allow_html=True)

        financial_summary = summarize_financial_monitoring(filtered_df)

        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(financial_summary, width="stretch")

        with col2:
            fig = px.pie(
                financial_summary,
                names="Category",
                values="Total Amount",
                title="Outstanding Amount by Category",
                hole=0.45,
            )
            st.plotly_chart(fig, width="stretch")

    with tab3:
        st.markdown("<div class='section-title'>Cash & Vault Difference Monitoring</div>", unsafe_allow_html=True)

        cash_issues = summarize_cash_vault_issues(filtered_df)
        st.write(f"Branches with cash/vault issues: **{len(cash_issues)}**")
        st.dataframe(cash_issues, width="stretch")

    with tab4:
        st.markdown("<div class='section-title'>ATM/CDM Operational Monitoring</div>", unsafe_allow_html=True)

        atm_issues = summarize_atm_cdm_issues(filtered_df)
        st.write(f"Branches with ATM/CDM issues: **{len(atm_issues)}**")
        st.dataframe(atm_issues, width="stretch")

    with tab5:
        st.markdown("<div class='section-title'>Unauthorized Entries & Vigilance Alerts</div>", unsafe_allow_html=True)

        alert_cols = [
            "Cluster",
            "Region",
            "Branch",
            "Branch Code",
            "Risk Score",
            "Risk Level",
            "Unauthorized Entries",
            "Gold Limit Breach",
            "Difference",
            "Suspense GL",
            "Suggested Action",
        ]

        high_risk = filtered_df[filtered_df["Risk Level"] == "High"][alert_cols]
        medium_risk = filtered_df[filtered_df["Risk Level"] == "Medium"][alert_cols]

        st.markdown("### High Risk Branches")
        st.dataframe(high_risk, width="stretch")

        st.markdown("### Medium Risk Branches")
        st.dataframe(medium_risk, width="stretch")

    with tab6:
        st.markdown("<div class='section-title'>Reporting Completeness Tracker</div>", unsafe_allow_html=True)

        comp = completeness_tables(filtered_df)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Cluster Completeness")
            st.dataframe(comp["cluster_completeness"], width="stretch")

            st.markdown("### Missing Reports")
            st.dataframe(
                comp["missing_reports"][
                    ["Cluster", "Region", "Branch", "Branch Code", "Report Date", "Remarks"]
                ],
                width="stretch",
            )

        with col2:
            st.markdown("### Region Completeness")
            st.dataframe(comp["region_completeness"], width="stretch")

            st.markdown("### Incomplete Records")
            st.dataframe(
                comp["incomplete_records"][
                    ["Cluster", "Region", "Branch", "Branch Code", "Report Date", "Remarks"]
                ],
                width="stretch",
            )

        st.markdown("---")
        st.markdown("### Daily Excel Report Generator")

        excel_bytes = generate_excel_report(filtered_df)

        st.download_button(
            label="Download Daily Excel Report",
            data=excel_bytes,
            file_name=f"branch_vigilance_report_{date.today().isoformat()}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )


if __name__ == "__main__":
    main()