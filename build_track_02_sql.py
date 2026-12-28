"""
Track 02 — SQL & Relational Data Analytics (5 Separate SQLite-Verified Projects)
Each folder contains:
  - query.sql (CTEs, window functions, joins, cohort/funnel/basket/vintage logic)
  - output.csv (exact executed SQL result!)
  - analytics.db (real SQLite database ready to query!)
  - README.md (schema, business decision, SQL concepts, sample output preview)
"""
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent / "02_sql_relational_analytics"
CAP = Path(__file__).resolve().parent.parent / "mba-analytics-portfolio"


def run_sql_project(folder: str, title: str, desc: str, tables: dict[str, pd.DataFrame], sql: str, skills: str):
    d = ROOT / folder
    d.mkdir(parents=True, exist_ok=True)
    db_path = d / "analytics.db"
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    for tname, df in tables.items():
        df.to_sql(tname, conn, index=False, if_exists="replace")
    (d / "query.sql").write_text(sql, encoding="utf-8")
    code = "\n".join(ln for ln in sql.splitlines() if not ln.strip().startswith("--") and ln.strip())
    res = pd.read_sql_query(code, conn)
    conn.close()
    res.to_csv(d / "output.csv", index=False)
    (d / "README.md").write_text(
        f"# SQL Project — {title}\n\n**Business Problem:** {desc}\n"
        f"**SQL Skills:** {skills}\n**Rows Returned:** `{len(res)}`\n\n"
        f"## Result Preview (Top 10 Rows)\n```\n{res.head(10).to_string(index=False)}\n```\n\n"
        f"Files: `analytics.db`, `query.sql`, `output.csv`\n",
        encoding="utf-8",
    )


def main():
    # 2.1 E-Commerce Churn & Revenue Leakage Audit (Real IBM Telco)
    telco = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv")
    telco["churn_flag"] = (telco["Churn"] == "Yes").astype(int)
    run_sql_project(
        "01_cohort_churn_leakage_audit",
        "Subscription Churn & Revenue Leakage Audit",
        "Rank contract x payment pockets by lost MRR and cumulative Pareto share of churn loss.",
        {"customers": telco},
        """WITH seg AS (
  SELECT Contract, PaymentMethod, COUNT(*) AS accounts,
         SUM(churn_flag) AS churned,
         ROUND(SUM(CASE WHEN churn_flag=1 THEN MonthlyCharges ELSE 0 END),2) AS churned_mrr
  FROM customers GROUP BY Contract, PaymentMethod
)
SELECT Contract, PaymentMethod, accounts, churned,
       ROUND(100.0*churned/accounts,1) AS churn_pct, churned_mrr,
       ROUND(100.0*SUM(churned_mrr) OVER (ORDER BY churned_mrr DESC) / SUM(churned_mrr) OVER (),1) AS cum_share_pct
FROM seg ORDER BY churned_mrr DESC;""",
        "CTEs, running Pareto SUM() OVER(), revenue-weighted churn",
    )

    # 2.2 B2B Sales Funnel Velocity & Bottleneck Diagnostic (Multi-table CRM)
    rng = np.random.default_rng(7)
    stages = ["MQL", "SQL", "Proposal", "Negotiation", "Closed_Won"]
    reps = pd.DataFrame({"rep_id": range(1, 11), "rep_name": [f"Rep_{i:02d}" for i in range(1, 11)],
                         "region": rng.choice(["North", "South", "East", "West"], 10)})
    opps = []
    hist = []
    for oid in range(1, 401):
        rep = int(rng.integers(1, 11))
        val = int(rng.integers(15, 180) * 1000)
        d_cur = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 260)))
        reached = 0
        for s_idx, st in enumerate(stages):
            hist.append((oid, st, d_cur.strftime("%Y-%m-%d"), s_idx + 1))
            reached = s_idx
            prob = [0.68, 0.58, 0.55, 0.62, 1.0][s_idx]
            if s_idx < 4 and rng.random() > prob:
                break
            d_cur += pd.Timedelta(days=int(rng.integers(4, 28)))
        opps.append((oid, rep, val, stages[reached]))
    opps_df = pd.DataFrame(opps, columns=["opp_id", "rep_id", "deal_value", "final_stage"])
    hist_df = pd.DataFrame(hist, columns=["opp_id", "stage", "entered_date", "stage_order"])
    run_sql_project(
        "02_b2b_sales_funnel_velocity",
        "B2B Sales Funnel Velocity & Bottleneck Diagnostic",
        "Compute stage-to-stage progression lag (days) and deal value surviving each CRM funnel stage.",
        {"opportunities": opps_df, "stage_history": hist_df, "reps": reps},
        """WITH seq AS (
  SELECT h.opp_id, h.stage, h.stage_order, h.entered_date,
         LAG(h.entered_date) OVER (PARTITION BY h.opp_id ORDER BY h.stage_order) AS prev_date,
         o.deal_value
  FROM stage_history h JOIN opportunities o ON h.opp_id = o.opp_id
)
SELECT stage, stage_order, COUNT(*) AS deals_reached,
       ROUND(AVG(CASE WHEN prev_date IS NOT NULL THEN julianday(entered_date) - julianday(prev_date) END),1) AS avg_days_from_prev,
       ROUND(SUM(deal_value)/1000000.0,2) AS pipeline_value_m,
       ROUND(100.0*COUNT(*)/FIRST_VALUE(COUNT(*)) OVER (ORDER BY stage_order),1) AS pct_of_mql
FROM seq GROUP BY stage, stage_order ORDER BY stage_order;""",
        "LAG(), FIRST_VALUE(), julianday() duration, multi-table JOINs",
    )

    # 2.3 Subscription Billing Reconciliation & MRR Waterfall (Real Project 01 output DB!)
    wf = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/processed/sql_05_mrr_waterfall.csv")
    run_sql_project(
        "03_subscription_mrr_reconciliation",
        "Subscription Billing Reconciliation & NRR/GRR Audit",
        "Verify MRR bridge identity (Start + New + Exp + Contraction + Churn = End) and flag variance > $0.05.",
        {"mrr_waterfall": wf},
        """SELECT period_month, starting_mrr, new_mrr, expansion_mrr, contraction_mrr, churned_mrr, ending_mrr,
       ROUND((starting_mrr + new_mrr + expansion_mrr + contraction_mrr + churned_mrr) - ending_mrr, 4) AS recon_diff,
       monthly_nrr_pct, monthly_grr_pct,
       CASE WHEN ABS((starting_mrr + new_mrr + expansion_mrr + contraction_mrr + churned_mrr) - ending_mrr) > 0.05
            THEN 'INVESTIGATE' ELSE 'RECONCILED' END AS audit_status
FROM mrr_waterfall ORDER BY period_month;""",
        "Financial reconciliation logic, CASE auditing, SaaS NRR/GRR metrics",
    )

    # 2.4 Retail RFM Scoring & Sub-Category Market Basket Affinity (Real Superstore)
    sheets = pd.read_excel(CAP / "02_retail_margin_inventory_optimization/data/raw/SampleSuperstore.xlsx", sheet_name=None)
    ord_df = sheets["Orders"].copy()
    ord_df["Order Date"] = pd.to_datetime(ord_df["Order Date"]).dt.strftime("%Y-%m-%d")
    prod_df = sheets["Product"].drop_duplicates("Product ID").copy()
    run_sql_project(
        "04_retail_rfm_ntile_scoring",
        "Retail RFM Customer Segmentation (NTILE Quintiles)",
        "Score 793 customers on Recency, Frequency, and Monetary value using SQL NTILE(5) window functions.",
        {"orders": ord_df, "product": prod_df},
        """WITH cust AS (
  SELECT "Customer ID" AS cid,
         ROUND(julianday('2016-01-01') - julianday(MAX("Order Date")),0) AS recency_days,
         COUNT(DISTINCT "Order ID") AS frequency,
         ROUND(SUM(Sales),2) AS monetary
  FROM orders GROUP BY "Customer ID"
),
scored AS (
  SELECT cid, recency_days, frequency, monetary,
         NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
         NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
         NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
  FROM cust
)
SELECT CASE WHEN r_score>=4 AND f_score>=4 AND m_score>=4 THEN 'Champions'
            WHEN f_score>=4 THEN 'Loyal Customers'
            WHEN r_score<=2 AND m_score>=3 THEN 'At-Risk High Value'
            WHEN r_score<=2 THEN 'Hibernating'
            ELSE 'Core Regulars' END AS segment,
       COUNT(*) AS customers,
       ROUND(AVG(recency_days),1) AS avg_recency,
       ROUND(AVG(frequency),1) AS avg_orders,
       ROUND(SUM(monetary),2) AS total_sales
FROM scored GROUP BY segment ORDER BY total_sales DESC;""",
        "NTILE(5) window scoring, multi-CTE RFM segmentation, CASE bucketing",
    )

    # 2.5 Credit Portfolio Grade & DTI Cross-Tab Default Audit (Real 32.5K Loans)
    loans = pd.read_csv(CAP / "03_fintech_credit_risk_portfolio_sim/data/raw/credit_risk_dataset.csv")
    loans = loans[loans["person_age"] <= 100].copy()
    run_sql_project(
        "05_credit_vintage_dti_matrix",
        "Credit Portfolio Risk Matrix & Exposure Concentration",
        "Rank Loan Grade x DTI bands by default rate and share of defaulted dollars across $312M exposure.",
        {"loans": loans},
        """WITH banded AS (
  SELECT loan_grade, loan_amnt, loan_status,
         CASE WHEN loan_percent_income < 0.15 THEN 'Low_DTI_<15%'
              WHEN loan_percent_income < 0.30 THEN 'Mid_DTI_15-29%'
              ELSE 'High_DTI_30%+' END AS dti_tier
  FROM loans
)
SELECT loan_grade, dti_tier, COUNT(*) AS loans,
       ROUND(SUM(loan_amnt)/1000000.0,2) AS exposure_m,
       ROUND(100.0*AVG(loan_status),2) AS default_rate_pct,
       ROUND(SUM(CASE WHEN loan_status=1 THEN loan_amnt ELSE 0 END)/1000000.0,2) AS defaulted_dollars_m,
       RANK() OVER (ORDER BY AVG(loan_status) DESC) AS risk_rank
FROM banded GROUP BY loan_grade, dti_tier HAVING COUNT(*) >= 50 ORDER BY risk_rank;""",
        "Conditional aggregation, RANK() OVER(), dollar-weighted risk audit",
    )
    print("TRACK 02 DONE: 5 SQL Relational Analytics projects built!")


if __name__ == "__main__":
    main()
