"""
Track 06 — Operations, Supply Chain & Decision Analytics (5 Separate Projects)
Uses SciPy linprog (LP optimization), Erlang-C queueing, Monte Carlo (10,000 trials),
EOQ/Safety Stock, and Dual-Sourcing Reliability modeling.
"""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import linprog

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
OUT = BASE / "06_operations_supply_chain"
NAVY, TEAL, CORAL, AMBER = "#0F2942", "#0E8A7D", "#D9534F", "#E59A24"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "#F7F9FB", "grid.color": "#E2E8F0", "axes.edgecolor": "#CBD5E1"})


def mk(name):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); return d


def erlang_c(lam: float, mu: float, c: int) -> tuple[float, float]:
    rho = lam / (c * mu)
    if rho >= 1.0:
        return 1.0, 999.0
    a = lam / mu
    s = sum((a ** k) / math.factorial(k) for k in range(c))
    last = (a ** c) / (math.factorial(c) * (1 - rho))
    pw = last / (s + last)
    wq_min = pw / (c * mu - lam) * 60.0
    return pw, wq_min


def main():
    # 6.1 Warehouse-to-Region Transportation LP Optimizer
    d1 = mk("01_supply_chain_lp_optimizer")
    # 3 warehouses -> 4 demand regions
    costs = np.array([
        [4.2, 6.8, 9.1, 7.5],  # WH_East
        [5.9, 3.8, 5.2, 6.4],  # WH_Central
        [8.4, 5.5, 3.1, 4.9],  # WH_West
    ])
    supply = [450, 500, 400]
    demand = [300, 350, 320, 280]
    c_flat = costs.flatten()
    A_ub = np.zeros((3, 12))
    for i in range(3):
        A_ub[i, i*4:(i+1)*4] = 1
    A_eq = np.zeros((4, 12))
    for j in range(4):
        A_eq[j, j::4] = 1
    res = linprog(c_flat, A_ub=A_ub, b_ub=supply, A_eq=A_eq, b_eq=demand, method="highs")
    alloc = pd.DataFrame(res.x.reshape(3, 4).round(1), index=["WH_East", "WH_Central", "WH_West"], columns=["R_North", "R_Midwest", "R_West", "R_South"])
    alloc.to_csv(d1 / "optimal_allocation.csv")
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    im = ax.imshow(alloc.values, cmap="YlGnBu")
    ax.set_xticks(range(4)); ax.set_xticklabels(alloc.columns); ax.set_yticks(range(3)); ax.set_yticklabels(alloc.index)
    for i in range(3):
        for j in range(4):
            ax.text(j, i, f"{alloc.values[i,j]:.0f}", ha="center", va="center", fontweight="bold", color="#0F2942")
    ax.set_title(f"LP-Optimal Freight Allocation (Min Cost = ${res.fun:,.0f})", fontweight="bold", color=NAVY, loc="left")
    plt.tight_layout(); plt.savefig(d1 / "summary_chart.png", dpi=160); plt.close()
    (d1 / "README.md").write_text(f"# Ops 01 — Supply Chain Transportation LP Optimizer\nSolved via `scipy.optimize.linprog` (HiGHS): minimum total freight cost **${res.fun:,.2f}** satisfying all 4 regional demands inside warehouse capacities.\n\n![LP Allocation](summary_chart.png)\n", encoding="utf-8")

    # 6.2 EOQ & Safety Stock Efficient Frontier
    d2 = mk("02_eoq_safety_stock_frontier")
    ss = pd.read_csv(CAP / "02_retail_margin_inventory_optimization/data/processed/safety_stock_frontier.csv")
    ss.to_csv(d2 / "safety_stock_frontier.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    ax.plot(ss["service_level_pct"], ss["annual_ss_holding_cost"]/1000, marker="s", color=AMBER, label="Holding Cost")
    ax.plot(ss["service_level_pct"], ss["expected_stockout_cost"]/1000, marker="o", color=CORAL, label="Stockout Cost")
    ax.plot(ss["service_level_pct"], ss["total_risk_adjusted_cost"]/1000, marker="D", color=TEAL, lw=2.5, label="Total Cost")
    ax.set_title("Service-Level vs. Cost Efficient Frontier (EOQ = 228 Units)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Service Level (%)"); ax.set_ylabel("Annual Cost ($K)"); ax.legend(); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d2 / "summary_chart.png", dpi=160); plt.close()
    (d2 / "README.md").write_text("# Ops 02 — EOQ & Safety Stock Efficient Frontier\nQuantifies carrying vs. stockout trade-offs across 85%–99% service levels using real shipping lead times (3.96 ± 1.74 days).\n\n![Frontier](summary_chart.png)\n", encoding="utf-8")

    # 6.3 Monte Carlo New-Product Launch NPV & VaR (10,000 trials)
    d3 = mk("03_monte_carlo_launch_npv")
    rng = np.random.default_rng(42)
    n = 10000
    demand_s = rng.triangular(8000, 14000, 22000, n)
    price_s = rng.normal(120, 10, n)
    unit_cost_s = rng.normal(68, 6, n)
    capex_s = rng.normal(1100000, 120000, n)
    annual_cf = demand_s * (price_s - unit_cost_s) - 250000
    npv_s = (annual_cf * ((1 - (1.12 ** -3)) / 0.12) - capex_s) / 1e6
    prob_neg = float(np.mean(npv_s < 0) * 100)
    var95 = float(np.percentile(npv_s, 5))
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.hist(npv_s, bins=55, color=TEAL, alpha=0.7, edgecolor="white")
    ax.axvline(0, color=CORAL, lw=2, ls="--", label=f"NPV = 0 (P<0: {prob_neg:.1f}%)")
    ax.axvline(var95, color=AMBER, lw=2, ls="--", label=f"95% VaR: ${var95:+.2f}M")
    ax.set_title(f"10,000-Trial Product Launch NPV (Mean = ${np.mean(npv_s):+.2f}M)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Simulated NPV ($M)"); ax.legend(); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d3 / "summary_chart.png", dpi=160); plt.close()
    (d3 / "README.md").write_text(f"# Ops 03 — Monte Carlo Product Launch Risk Simulator\n10,000 trials: Mean NPV **${np.mean(npv_s):+.2f}M**, 95% VaR **${var95:+.2f}M**, Prob(NPV < 0) = **{prob_neg:.1f}%**.\n\n![MC Launch](summary_chart.png)\n", encoding="utf-8")

    # 6.4 Erlang-C Call-Center Staffing Optimizer
    d4 = mk("04_erlang_c_staffing_optimizer")
    lam, mu = 42.0, 6.0  # 42 calls/hr, 6 calls/agent/hr (10 min AHT)
    rows = []
    for c in range(8, 15):
        pw, wq = erlang_c(lam, mu, c)
        labor = c * 28.0
        abandon_cost = pw * (wq / 10.0) * 18.0
        rows.append({"agents": c, "utilization_pct": round(lam/(c*mu)*100, 1), "prob_wait_pct": round(pw*100, 1), "avg_wait_min": round(wq, 2), "hourly_labor_usd": labor, "total_cost_proxy": round(labor + abandon_cost, 1)})
    edf = pd.DataFrame(rows); edf.to_csv(d4 / "erlang_c_staffing.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    ax.bar(edf["agents"].astype(str), edf["avg_wait_min"], color=[CORAL if w > 2 else TEAL for w in edf["avg_wait_min"]])
    ax.axhline(2.0, color=NAVY, ls="--", lw=1.4, label="SLA Target (≤ 2.0 min)")
    ax.set_title("Erlang-C Call-Center Staffing vs. Wait-Time SLA", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel("Agents On-Shift"); ax.set_ylabel("Avg Wait Time (min)"); ax.legend(); ax.grid(axis="y", alpha=0.6)
    plt.tight_layout(); plt.savefig(d4 / "summary_chart.png", dpi=160); plt.close()
    opt_a = edf[edf["avg_wait_min"] <= 2.0].iloc[0]
    (d4 / "README.md").write_text(f"# Ops 04 — Erlang-C Call-Center Staffing Optimizer\nAt 42 calls/hr (10-min AHT), **{int(opt_a['agents'])} agents** hits the ≤2.0 min SLA (**{opt_a['avg_wait_min']} min avg wait**, {opt_a['utilization_pct']}% utilization).\n\n![Erlang-C](summary_chart.png)\n", encoding="utf-8")

    # 6.5 Dual-Sourcing Supplier Reliability Trade-Off
    d5 = mk("05_dual_sourcing_resilience")
    splits = [0, 15, 25, 35, 50]
    s_rows = []
    for sp in splits:
        unit_cost = 100 * (1 - sp/100) + 109 * (sp/100)
        exp_disrupt = 280000 * ((1 - sp/100) ** 2)  # risk convexity penalty
        s_rows.append({"backup_share_pct": sp, "avg_unit_cost": round(unit_cost, 2), "proc_cost_10k": unit_cost*10000, "exp_disrupt_cost": exp_disrupt, "total_risk_adj": unit_cost*10000 + exp_disrupt})
    sdf = pd.DataFrame(s_rows); sdf.to_csv(d5 / "dual_sourcing.csv", index=False)
    best_s = sdf.loc[sdf["total_risk_adj"].idxmin()]
    fig, ax = plt.subplots(figsize=(8.2, 4.1))
    ax.plot([f"{s}%" for s in splits], sdf["total_risk_adj"]/1e6, marker="D", color=TEAL, lw=2.5)
    ax.set_title(f"Dual-Sourcing Risk-Adjusted Total Cost (Optimal Backup = {int(best_s['backup_share_pct'])}%)", fontweight="bold", color=NAVY, loc="left")
    ax.set_ylabel("Total Cost ($M)"); ax.grid(alpha=0.6)
    plt.tight_layout(); plt.savefig(d5 / "summary_chart.png", dpi=160); plt.close()
    (d5 / "README.md").write_text(f"# Ops 05 — Dual-Sourcing Supplier Resilience Trade-Off\nOptimal **{int(best_s['backup_share_pct'])}% backup allocation** minimizes total risk-adjusted procurement cost at **${best_s['total_risk_adj']/1e6:.2f}M**.\n\n![Dual Source](summary_chart.png)\n", encoding="utf-8")

    print("TRACK 06 DONE: 5 Operations & Supply Chain projects built!")


if __name__ == "__main__":
    main()
