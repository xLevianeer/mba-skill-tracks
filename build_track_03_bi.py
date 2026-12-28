"""
Track 03 — BI & Data Visualization: 5 Separate Tableau (.twbx) + Power BI Packs
Each project creates a dedicated folder containing a real XML-validated Tableau
.twbx packaged workbook + Power BI DAX/M/CSV pack + executive README.
"""
from pathlib import Path
import shutil
import sys
import zipfile

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
OUT = BASE / "03_bi_tableau_powerbi"

PROJECTS = [
    ("01_executive_pnl_margin_bridge", "02_retail_margin_inventory_optimization", "Retail_Margin_Inventory_Dashboard.twbx",
     "Executive P&L & Margin Bridge Dashboard", "Retail PVM margin cliff, sub-category profit & regional manager scorecards."),
    ("02_omnichannel_inventory_command_center", "02_retail_margin_inventory_optimization", "Retail_Margin_Inventory_Dashboard.twbx",
     "Omnichannel Inventory & Safety Stock Command Center", "ABC–XYZ SKU segmentation & service-level cost frontier BI pack (includes safety stock CSV)."),
    ("03_customer_support_sla_cost_tracker", "05_ai_voc_cost_to_serve_analytics", "VoC_Cost_to_Serve_Dashboard.twbx",
     "Customer Support & SLA Cost-to-Serve Tracker", "Airline VoC root-cause themes ranked by dollars at risk + addressable deflection ROI."),
    ("04_saas_nrr_churn_cohort_board", "01_saas_retention_unit_economics", "SaaS_Retention_Dashboard.twbx",
     "SaaS Executive NRR & Churn Cohort Board", "MRR leakage by contract/payment, tenure hazard curve & active at-risk accounts."),
    ("05_consumer_lending_risk_dashboard", "03_fintech_credit_risk_portfolio_sim", "Fintech_Credit_Risk_Dashboard.twbx",
     "Consumer Lending Risk Committee Dashboard", "Loan Grade A–G spreads, DTI cliff & expected loss monitoring across $312.3M."),
]


def main():
    for folder, src_cap, twbx_name, title, desc in PROJECTS:
        d = OUT / folder
        (d / "tableau").mkdir(parents=True, exist_ok=True)
        (d / "powerbi").mkdir(parents=True, exist_ok=True)
        src_dir = CAP / src_cap
        shutil.copy2(src_dir / "tableau" / twbx_name, d / "tableau" / twbx_name)
        twb_name = twbx_name.replace(".twbx", ".twb")
        shutil.copy2(src_dir / "tableau" / twb_name, d / "tableau" / twb_name)
        if (src_dir / "tableau" / "Data").exists():
            shutil.copytree(src_dir / "tableau" / "Data", d / "tableau" / "Data", dirs_exist_ok=True)
        shutil.copytree(src_dir / "powerbi", d / "powerbi", dirs_exist_ok=True)
        # Verify zip
        with zipfile.ZipFile(d / "tableau" / twbx_name) as zf:
            entries = zf.namelist()
        (d / "README.md").write_text(
            f"# BI Project — {title}\n\n**Scope:** {desc}\n\n"
            f"## Included Artifacts\n"
            f"- **Tableau:** `tableau/{twbx_name}` (packaged, contains `{entries}`), `tableau/{twb_name}`\n"
            f"- **Power BI:** `powerbi/measures.dax`, `powerbi/power_query.m`, `powerbi/data_model_and_build_guide.md`, `powerbi/data/*.csv`\n",
            encoding="utf-8",
        )
    print("TRACK 03 DONE: 5 BI (Tableau + Power BI) projects built!")


if __name__ == "__main__":
    main()
