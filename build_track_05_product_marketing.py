"""
Track 05 — Product, Marketing & Experimentation Analytics (5 Separate Projects)
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import norm

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
OUT = BASE / "05_product_marketing_experimentation"
NAVY, TEAL, CORAL, AMBER = "#0F2942", "#0E8A7D", "#D9534F", "#E59A24"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "#F7F9FB", "grid.color": "#E2E8F0", "axes.edgecolor": "#CBD5E1"})


def mk(name):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); return d


def main():
    p4 = json.loads((CAP / "04_marketing_mix_attribution_ab_test/data/processed/summary_metrics.json").read_text(encoding="utf-8"))

    # 5.1 A/B Test Readout & SRM Audit
    d1 = mk("01_ab_test_srm_readout")
    ab = p4["ab_test"]
    pd.DataFrame([ab]).drop(columns=["daily_trend", "power_table"], errors="ignore").to_csv(d1 / "ab_metrics.csv", index=False)
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.bar(["Control (old)", "Treatment (new)"], [ab["control_cvr_pct"], ab["treatment_cvr_pct"]], color=[NAVY, CORAL], width=0.5)
    ax.set_title(f"A/B Test Verdict: DO NOT SHIP (p={ab['p_value_two_sided']}, SRM p={ab['srm_p_value']})", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("CVR (%)"); ax.set_ylim(0, 15); ax.grid(axis="y", alpha=0.6)
    plt.tight_layout(); plt.savefig(d1 / "summary_chart.png", dpi=160); plt.close()
    (d1 / "README.md").write_text(f"# Growth 01 — E-Commerce A/B Test Readout\nClean Users: **{ab['clean_users']:,}** | SRM *p* = **{ab['srm_p_value']}** | Lift: **{ab['abs_lift_pp']:+.3f} pp** (*p* = **{ab['p_value_two_sided']}**) → **DO NOT SHIP**.\n\n![AB](summary_chart.png)\n", encoding="utf-8")

    # 5.2 MMM Optimization
    d2 = mk("02_marketing_mix_model_slsqp")
    mmm = pd.read_csv(CAP / "04_marketing_mix_attribution_ab_test/data/processed/mmm_channel_optimization.csv")
    mmm.to_csv(d2 / "mmm_optimization.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.0, 4.1))
    x = np.arange(len(mmm))
    ax.bar(x - 0.18, mmm["current_spend_k"], width=0.35, color="#5C6F82", label="Current")
    ax.bar(x + 0.18, mmm["optimal_spend_k"], width=0.35, color=TEAL, label="Optimal")
    ax.set_xticks(x); ax.set_xticklabels(mmm["channel"]); ax.legend()
    ax.set_title(f"MMM Flat-Budget Reallocation (+{p4['mmm']['incremental_sales_lift_pct']}% Lift)", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("Spend ($K)"); ax.grid(axis="y", alpha=0.6)
    plt.tight_layout(); plt.savefig(d2 / "summary_chart.png", dpi=160); plt.close()
    (d2 / "README.md").write_text(f"# Growth 02 — Adstock + Hill-Saturation MMM\nReallocates −35% Newspaper (`0.0x mROI`) → +35% Radio (`1.49x mROI`) for **+{p4['mmm']['incremental_sales_lift_pct']}% sales lift** at zero extra spend.\n\n![MMM](summary_chart.png)\n", encoding="utf-8")

    # 5.3 Multi-Touch Attribution Comparison (First, Last, Linear, Time-Decay)
    d3 = mk("03_multi_touch_attribution")
    rng = np.random.default_rng(19)
    channels = ["Paid Search", "Paid Social", "Display", "Email", "Organic"]
    credit = {m: {c: 0.0 for c in channels} for m in ["First-Touch", "Last-Touch", "Linear", "Time-Decay"]}
    for _ in range(2500):
        k = int(rng.integers(1, 5))
        path = list(rng.choice(channels, size=k, replace=True, p=[0.28, 0.24, 0.14, 0.18, 0.16]))
        credit["First-Touch"][path[0]] += 1
        credit["Last-Touch"][path[-1]] += 1
        for c in path:
            credit["Linear"][c] += 1 / k
        ws = np.array([2 ** i for i in range(k)], dtype=float); ws /= ws.sum()
        for c, w in zip(path, ws):
            credit["Time-Decay"][c] += float(w)
    mta = pd.DataFrame(credit).round(1)
    mta.to_csv(d3 / "attribution_comparison.csv")
    fig, ax = plt.subplots(figsize=(8.8, 4.3))
    mta.plot(kind="bar", ax=ax, color=[NAVY, CORAL, AMBER, TEAL], width=0.78)
    ax.set_title("Multi-Touch Attribution Comparison (2,500 Simulated Paths)", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("Attributed Conversions"); ax.tick_params(axis="x", rotation=15); ax.grid(axis="y", alpha=0.6)
    plt.tight_layout(); plt.savefig(d3 / "summary_chart.png", dpi=160); plt.close()
    (d3 / "README.md").write_text("# Growth 03 — Multi-Touch Attribution Comparison\nCompares First-Touch, Last-Touch, Linear, and Time-Decay credit across 2,500 customer journeys.\n\n![MTA](summary_chart.png)\n", encoding="utf-8")

    # 5.4 Freemium Onboarding Funnel & Activation Study
    d4 = mk("04_onboarding_funnel_activation")
    steps = ["Signup", "Verify Email", "Create Project", "Invite Teammate", "Connect Data", "Paid Convert"]
    users = [10000, 8200, 5900, 2950, 2100, 680]
    fdf = pd.DataFrame({"step": steps, "users": users, "pct_of_signup": np.round(np.array(users)/100, 1)})
    fdf["step_conv_pct"] = [100.0] + [round(100*users[i]/users[i-1], 1) for i in range(1, len(users))]
    fdf.to_csv(d4 / "funnel.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.barh(steps[::-1], users[::-1], color=TEAL)
    for i, (u, p) in enumerate(zip(users[::-1], fdf["pct_of_signup"].iloc[::-1])):
        ax.text(u + 150, i, f"{u:,} ({p}%)", va="center", fontweight="bold", color=NAVY, fontsize=8.8)
    ax.set_title("SaaS Onboarding Activation Funnel (Biggest Drop: Create → Invite)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlim(0, 12200); ax.grid(axis="x", alpha=0.6); plt.tight_layout(); plt.savefig(d4 / "summary_chart.png", dpi=160); plt.close()
    (d4 / "README.md").write_text("# Growth 04 — Onboarding Funnel & Activation Study\nIdentifies **Create Project → Invite Teammate (50.0% drop)** as the #1 activation bottleneck before paid conversion (6.8% overall).\n\n![Funnel](summary_chart.png)\n", encoding="utf-8")

    # 5.5 Free-Shipping Threshold Margin & Guardrail Simulator
    d5 = mk("05_pricing_shipping_threshold_exp")
    thresholds = [35, 50, 65, 75, 100]
    rows = []
    for th in thresholds:
        aov = 48 + 0.32 * th
        conv = max(0.02, 0.044 - 0.00018 * th)
        ship_cost = max(4.5, 9.2 - 0.02 * th)
        net_per_1k = 1000 * conv * (aov * 0.42 - ship_cost)
        rows.append({"threshold_usd": th, "est_aov": round(aov, 2), "est_cvr_pct": round(conv*100, 2), "net_gp_per_1k_sessions": round(net_per_1k, 2)})
    tdf = pd.DataFrame(rows); tdf.to_csv(d5 / "threshold_sim.csv", index=False)
    best = tdf.loc[tdf["net_gp_per_1k_sessions"].idxmax()]
    fig, ax = plt.subplots(figsize=(8.2, 4.1))
    ax.plot([f"${t}" for t in thresholds], tdf["net_gp_per_1k_sessions"], marker="o", lw=2.5, color=TEAL)
    ax.set_title(f"Free-Shipping Threshold Trade-Off (Optimal = ${int(best['threshold_usd'])})", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("Net GP per 1,000 Sessions ($)"); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d5 / "summary_chart.png", dpi=160); plt.close()
    (d5 / "README.md").write_text(f"# Growth 05 — Free-Shipping Threshold Experiment Design\nBalances AOV lift vs. conversion drop: **${int(best['threshold_usd'])} threshold** maximizes net gross profit (**${best['net_gp_per_1k_sessions']:,.0f}** per 1K sessions).\n\n![Threshold](summary_chart.png)\n", encoding="utf-8")

    print("TRACK 05 DONE: 5 Product, Marketing & Experimentation projects built!")


if __name__ == "__main__":
    main()
