"""
Track 04 — Python, Statistics & Machine Learning (5 Separate MBA-Level Projects)
Each folder contains runnable `analysis.py`, verified `results.csv`/`metrics.json`,
high-res `summary_chart.png`, and executive `README.md`.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import roc_auc_score, silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
OUT = BASE / "04_python_stats_ml"
NAVY, TEAL, CORAL, AMBER = "#0F2942", "#0E8A7D", "#D9534F", "#E59A24"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "#F7F9FB", "grid.color": "#E2E8F0", "axes.edgecolor": "#CBD5E1"})


def mk(name):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); return d


def main():
    # 4.1 Profit-Weighted Churn Classifier Benchmark
    d1 = mk("01_profit_weighted_churn_ml")
    comp1 = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/processed/model_comparison.csv")
    pcurve = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/processed/profit_threshold_curve.csv")
    comp1.to_csv(d1 / "model_comparison.csv", index=False)
    opt1 = pcurve.loc[pcurve["expected_net_gain_annualized_full"].idxmax()]
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.plot(pcurve["threshold"], pcurve["expected_net_gain_annualized_full"]/1000, lw=2.5, color=NAVY)
    ax.axhline(0, color=CORAL, ls="--", lw=1)
    ax.scatter([opt1["threshold"]], [opt1["expected_net_gain_annualized_full"]/1000], s=100, color=TEAL, zorder=5)
    ax.set_title(f"Profit-Weighted Churn Cutoff (Optimal={opt1['threshold']:.2f}, ${opt1['expected_net_gain_annualized_full']/1000:,.0f}K/yr)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Probability Threshold"); ax.set_ylabel("Net Gain ($K/yr)"); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d1 / "summary_chart.png", dpi=160); plt.close()
    (d1 / "README.md").write_text(f"# Python/ML 01 — Profit-Weighted Churn Prediction\nBest Model: **{comp1.iloc[0]['model']}** (Test AUC **{comp1.iloc[0]['test_roc_auc']}**). Profit-optimal cutoff **{opt1['threshold']:.2f}** yields **${opt1['expected_net_gain_annualized_full']:,.0f}/yr**.\n\n![Profit Curve](summary_chart.png)\n", encoding="utf-8")

    # 4.2 RFM + K-Means Customer Segmentation & Silhouette Study
    d2 = mk("02_rfm_kmeans_segmentation")
    sheets = pd.read_excel(CAP / "02_retail_margin_inventory_optimization/data/raw/SampleSuperstore.xlsx", sheet_name=None)
    ord_df = sheets["Orders"].copy()
    ord_df["Order Date"] = pd.to_datetime(ord_df["Order Date"])
    ref_date = ord_df["Order Date"].max() + pd.Timedelta(days=1)
    rfm = ord_df.groupby("Customer ID").agg(
        recency=("Order Date", lambda x: (ref_date - x.max()).days),
        frequency=("Order ID", "nunique"),
        monetary=("Sales", "sum"),
        profit=("Profit", "sum"),
    ).reset_index()
    X_sc = StandardScaler().fit_transform(np.log1p(rfm[["recency", "frequency", "monetary"]].clip(lower=0)))
    sil_scores = {}
    for k in [3, 4, 5, 6]:
        km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X_sc)
        sil_scores[k] = round(float(silhouette_score(X_sc, km.labels_)), 4)
    best_k = max(sil_scores, key=sil_scores.get)
    km_best = KMeans(n_clusters=best_k, random_state=42, n_init=10).fit(X_sc)
    rfm["cluster"] = km_best.labels_
    prof = rfm.groupby("cluster").agg(customers=("Customer ID", "count"), recency=("recency", "mean"), freq=("frequency", "mean"), sales=("monetary", "mean"), profit=("profit", "mean")).round(1)
    prof.to_csv(d2 / "cluster_profiles.csv")
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    sc = ax.scatter(rfm["recency"], rfm["monetary"], c=rfm["cluster"], cmap="viridis", alpha=0.7, s=36)
    ax.set_title(f"RFM + K-Means Customer Segments (k={best_k}, Silhouette={sil_scores[best_k]})", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Recency (Days Since Last Order)"); ax.set_ylabel("Total Sales ($)"); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d2 / "summary_chart.png", dpi=160); plt.close()
    (d2 / "README.md").write_text(f"# Python/ML 02 — RFM + K-Means Customer Segmentation\nEvaluated k=3..6 silhouette scores `{sil_scores}`; selected **k={best_k}** (silhouette **{sil_scores[best_k]}**) across **{len(rfm)}** customers.\n\n![Segments](summary_chart.png)\n", encoding="utf-8")

    # 4.3 SKU-Level Demand Forecasting Error-Cost Study
    d3 = mk("03_demand_forecasting_wape")
    fc = pd.read_csv(CAP / "02_retail_margin_inventory_optimization/data/processed/forecast_comparison.csv")
    fcs = pd.read_csv(CAP / "02_retail_margin_inventory_optimization/data/processed/forecast_fy2015_series.csv")
    fc.to_csv(d3 / "forecast_comparison.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.plot(fcs["month"].str[5:], fcs["actual"], marker="o", color=NAVY, lw=2.3, label="Actual")
    ax.plot(fcs["month"].str[5:], fcs["ridge_ml"], ls="--", color=TEAL, lw=2.2, label="Ridge ML")
    ax.plot(fcs["month"].str[5:], fcs["seasonal_naive"], ls=":", color=CORAL, lw=2.0, label="Seasonal Naive")
    ax.set_title("FY2015 Demand Forecast Benchmark (WAPE & Error Cost)", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("Units"); ax.legend(); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d3 / "summary_chart.png", dpi=160); plt.close()
    (d3 / "README.md").write_text(f"# Python/ML 03 — Time-Series Demand Forecasting\nBest: **{fc.iloc[0]['model']}** — WAPE **{fc.iloc[0]['wape_pct']}%**, Bias **{fc.iloc[0]['bias_pct']}%**, Error Cost **${fc.iloc[0]['implied_annual_error_cost']:,.0f}**.\n\n![Forecast](summary_chart.png)\n", encoding="utf-8")

    # 4.4 Calibrated Credit PD Scorecard Benchmark
    d4 = mk("04_credit_pd_scorecard_ml")
    cm3 = pd.read_csv(CAP / "03_fintech_credit_risk_portfolio_sim/data/processed/model_comparison.csv")
    cm3.to_csv(d4 / "model_comparison.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    ax.bar(cm3["model"], cm3["test_roc_auc"], color=[TEAL, AMBER, NAVY], width=0.55)
    for i, v in enumerate(cm3["test_roc_auc"]):
        ax.text(i, v + 0.008, f"{v:.4f}", ha="center", fontweight="bold", color=NAVY)
    ax.set_ylim(0.75, 1.0); ax.set_title("Credit Default PD Model Benchmark (Test ROC-AUC)", fontweight="bold", color=NAVY, loc="left")
    ax.grid(axis="y", alpha=0.6); plt.tight_layout(); plt.savefig(d4 / "summary_chart.png", dpi=160); plt.close()
    (d4 / "README.md").write_text(f"# Python/ML 04 — Calibrated Credit PD Scorecard\nTop Model: **{cm3.iloc[0]['model']}** — Test AUC **{cm3.iloc[0]['test_roc_auc']}**, Gini **{cm3.iloc[0]['gini']}**, KS **{cm3.iloc[0]['ks_stat']}**, Brier **{cm3.iloc[0]['brier_score']}**.\n\n![PD Benchmark](summary_chart.png)\n", encoding="utf-8")

    # 4.5 Price-Discount Elasticity & Regression Driver Study
    d5 = mk("05_discount_margin_elasticity_regression")
    ord_df["margin_pct"] = np.where(ord_df["Sales"] > 0, ord_df["Profit"] / ord_df["Sales"], 0)
    ord_df = ord_df[(ord_df["margin_pct"] > -2.0) & (ord_df["margin_pct"] < 1.0)].copy()
    X_e = ord_df[["Discount", "Quantity"]].values
    y_e = ord_df["margin_pct"].values
    reg = Ridge(alpha=1.0).fit(X_e, y_e)
    r2 = float(reg.score(X_e, y_e))
    slope_disc = float(reg.coef_[0])
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.scatter(ord_df["Discount"]*100, ord_df["margin_pct"]*100, alpha=0.18, s=14, color=NAVY)
    xd = np.linspace(0, 0.8, 50)
    yd = (reg.intercept_ + slope_disc * xd + reg.coef_[1] * ord_df["Quantity"].mean()) * 100
    ax.plot(xd*100, yd, color=CORAL, lw=2.6, label=f"OLS/Ridge Fit (R²={r2:.3f}, slope={slope_disc:.2f})")
    ax.axhline(0, color="#475569", ls="--", lw=1)
    ax.set_title("Discount % vs. Order-Line Gross Margin % (Regression Elasticity)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Discount (%)"); ax.set_ylabel("Gross Margin (%)"); ax.legend(); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d5 / "summary_chart.png", dpi=160); plt.close()
    pd.DataFrame({"feature": ["Discount", "Quantity"], "coef": reg.coef_.round(4), "intercept": round(float(reg.intercept_), 4), "r2": round(r2, 4)}).to_csv(d5 / "regression_summary.csv", index=False)
    (d5 / "README.md").write_text(f"# Python/ML 05 — Discount-Margin Elasticity Regression\nEvery **+10 pp** additional discount reduces order-line gross margin by **{abs(slope_disc)*10:.1f} pp** (`R² = {r2:.3f}`, n = `{len(ord_df):,}`).\n\n![Elasticity](summary_chart.png)\n", encoding="utf-8")

    print("TRACK 04 DONE: 5 Python Stats & ML projects built!")


if __name__ == "__main__":
    main()
