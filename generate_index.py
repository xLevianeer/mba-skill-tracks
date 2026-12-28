"""Generate master interactive index.html and README.md for all 8 tracks x 5 projects = 40 projects."""
from pathlib import Path

BASE = Path(__file__).resolve().parent

TRACK_META = [
    ("01_excel_financial_modeling", "Excel & Financial / Operational Modeling", "Formula-driven .xlsx workbooks, NPV/IRR, CCC, 3-statement covenants, M&A accretion/dilution"),
    ("02_sql_relational_analytics", "SQL & Relational Data Analytics", "SQLite databases, CTEs, window functions (LAG, NTILE, RANK, SUM OVER), reconciliation & RFM"),
    ("03_bi_tableau_powerbi", "BI & Visualization (Tableau + Power BI)", "Real XML-validated Tableau .twb/.twbx workbooks + Power BI DAX, Power Query M, CSV packs"),
    ("04_python_stats_ml", "Python, Statistics & Machine Learning", "Churn profit curves, RFM K-Means, Ridge forecasting, Credit PD scorecards, Elasticity regression"),
    ("05_product_marketing_experimentation", "Product, Marketing & Experimentation", "A/B SRM readout, MMM SLSQP optimizer, Multi-Touch Attribution, Onboarding funnel, Threshold pricing"),
    ("06_operations_supply_chain", "Operations, Supply Chain & Decision Science", "HiGHS LP freight optimizer, EOQ/Safety Stock, 10K Monte Carlo NPV, Erlang-C, Dual-sourcing"),
    ("07_ai_nlp_analytics", "AI-Augmented Analytics & NLP", "Gold-validated sentiment & theme classifiers, anomaly briefs, TF-IDF clustering, carrier scorecard"),
    ("08_business_strategy_brd", "Business Requirements, Strategy & BRDs", "BNPL BRD, MECE KPI driver tree, TAM/SAM/SOM GTM, Mermaid process charter, AI model governance"),
]


def main():
    md_lines = [
        "# MBA Business & Data Analytics — 40 Skill-Specific Projects (8 Tracks × 5 Projects)",
        "",
        "Organized separately from [`../mba-analytics-portfolio/`](../mba-analytics-portfolio/) (your 5 cross-functional capstones) so there is **zero confusion**.",
        "",
        "Open [`index.html`](index.html) in any browser to browse all 40 projects visually.",
        "",
    ]
    sections_html = []
    total_projects = 0

    for folder, title, desc in TRACK_META:
        tdir = BASE / folder
        projs = sorted([p for p in tdir.iterdir() if p.is_dir()]) if tdir.exists() else []
        total_projects += len(projs)
        md_lines.append(f"## {title} (`{folder}/`)")
        md_lines.append(f"*{desc}*\n")
        cards = []
        for p in projs:
            nice = p.name.replace("_", " ").title()
            md_lines.append(f"- [**{nice}**]({folder}/{p.name}/README.md)")
            cards.append(
                f"<div class='pcard'><h3>{nice}</h3>"
                f"<a href='{folder}/{p.name}/README.md'>Open README →</a></div>"
            )
        md_lines.append("")
        sections_html.append(
            f"<section class='track'><h2>{title} <span class='cnt'>{len(projs)} projects</span></h2>"
            f"<p class='tdesc'>{desc}</p><div class='grid'>{''.join(cards)}</div></section>"
        )

    (BASE / "README.md").write_text("\n".join(md_lines), encoding="utf-8")

    html = f"""<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'>
<meta name='viewport' content='width=device-width,initial-scale=1.0'>
<title>MBA Skill Tracks — 40 Projects (8 Skills × 5)</title>
<style>
  body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#F4F7FA;color:#1E293B;margin:0}}
  header{{background:linear-gradient(135deg,#0F2942,#163B5C);color:#fff;padding:28px 36px}}
  header h1{{margin:4px 0 6px;font-size:26px}} header p{{margin:0;color:#CBD5E1;font-size:14px}}
  .eyebrow{{color:#7DD3C8;font-size:12px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase}}
  main{{max-width:1280px;margin:24px auto;padding:0 24px 48px}}
  .track{{background:#fff;border:1px solid #E2E8F0;border-radius:10px;padding:18px 22px;margin-bottom:18px}}
  .track h2{{margin:0 0 4px;font-size:17px;color:#0F2942}}
  .cnt{{background:#CCFBF1;color:#115E59;font-size:11px;padding:2px 8px;border-radius:999px;margin-left:8px;vertical-align:middle}}
  .tdesc{{margin:0 0 12px;font-size:12.5px;color:#64748B}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}}
  .pcard{{background:#F8FAFC;border:1px solid #E2E8F0;border-top:3px solid #0E8A7D;border-radius:8px;padding:12px 14px}}
  .pcard h3{{margin:0 0 8px;font-size:13px;color:#0F2942}}
  .pcard a{{font-size:12px;font-weight:600;color:#0E8A7D;text-decoration:none}}
  .pcard a:hover{{text-decoration:underline}}
</style></head><body>
<header><div class='eyebrow'>MBA Business &amp; Data Analytics · Skill-Specific Library</div>
<h1>{total_projects} Skill-Specific MBA Projects (8 Core Skills × 5 Each)</h1>
<p>Every skill track lives in its own clean folder with reproducible workbooks, SQLite databases, Tableau .twbx &amp; Power BI packs, Python scripts, PNG visuals, and BRDs.</p></header>
<main>{''.join(sections_html)}</main></body></html>"""
    (BASE / "index.html").write_text(html, encoding="utf-8")
    print(f"MASTER INDEX GENERATED: {total_projects} projects across {len(TRACK_META)} skill tracks!")


if __name__ == "__main__":
    main()
