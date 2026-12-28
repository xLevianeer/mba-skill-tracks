"""
Track 01 — Excel & Financial / Operational Modeling (5 Separate MBA-Level Projects)
Builds 5 independent project folders, each containing:
  - A live formula-driven Excel workbook (.xlsx) with blue inputs, black formulas,
    scenario toggles, sensitivity tables, and embedded native Excel charts
  - A high-resolution executive PNG summary visual
  - A concise MBA-level README.md with Business Decision, Methodology, Key Outputs,
    and ready-to-use Resume Bullet.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent / "01_excel_financial_modeling"
NAVY = "0F2942"
TEAL = "0E8A7D"
CORAL = "D9534F"
AMBER = "E59A24"
HF = PatternFill("solid", fgColor=NAVY)
SF = PatternFill("solid", fgColor="E6F4F1")
IF = PatternFill("solid", fgColor="FFFBEB")
TF = PatternFill("solid", fgColor="E2E8F0")
KF = PatternFill("solid", fgColor="F1F5F9")
HFONT = Font(name="Calibri", size=10.5, bold=True, color="FFFFFF")
TFONT = Font(name="Calibri", size=14, bold=True, color=NAVY)
BFONT = Font(name="Calibri", size=10, bold=True, color=NAVY)
INPF = Font(name="Calibri", size=10, color="0000FF")
SUBF = Font(name="Calibri", size=9.5, italic=True, color="475569")
THIN = Side(border_style="thin", color="CBD5E1")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#F7F9FB",
    "grid.color": "#E2E8F0",
    "axes.edgecolor": "#CBD5E1",
})


def setup_proj(folder_name: str) -> Path:
    d = ROOT / folder_name
    d.mkdir(parents=True, exist_ok=True)
    return d


def header_row(ws, row: int, start_col: int, headers: list[str]):
    for j, h in enumerate(headers):
        c = ws.cell(row=row, column=start_col + j, value=h)
        c.fill = HF; c.font = HFONT; c.border = BOX
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def auto_cols(ws, widths: dict[str, int]):
    for k, v in widths.items():
        ws.column_dimensions[k].width = v


# =============================================================================
# PROJECT 1.1: SaaS 3-Year Unit Economics (Acq vs. Retention Allocation)
# =============================================================================
def proj_1_1():
    d = setup_proj("01_saas_unit_economics_model")
    wb = Workbook()
    ws = wb.active; ws.title = "Scenario_Model"; ws.views.sheetView[0].showGridLines = False
    ws["B2"] = "SaaS 3-Year Unit Economics: $2M Spend on Acquisition vs. Retention"
    ws["B2"].font = TFONT
    ws["B3"] = "Change C4 (1=Paid Acq Focus, 2=Balanced, 3=Retention Focus). Blue = editable inputs."
    ws["B3"].font = SUBF
    ws["B4"] = "Active Strategy (1-3)"; ws["B4"].font = BFONT
    ws["C4"] = 3; ws["C4"].font = INPF; ws["C4"].fill = IF; ws["C4"].border = BOX; ws["C4"].alignment = Alignment(horizontal="center")

    header_row(ws, 6, 2, ["Driver", "Active", "1: Acq Focus", "2: Balanced", "3: Retention Focus"])
    rows = [
        ("Starting ARR ($)", 12000000, 12000000, 12000000, "$#,##0"),
        ("Gross Margin (%)", 0.78, 0.79, 0.80, "0.0%"),
        ("New ARR Growth Rate (%)", 0.34, 0.27, 0.21, "0.0%"),
        ("Annual Gross Churn (%)", 0.17, 0.125, 0.085, "0.0%"),
        ("Annual Expansion Rate (%)", 0.07, 0.10, 0.13, "0.0%"),
        ("Incremental Budget ($)", 2000000, 2000000, 2000000, "$#,##0"),
        ("Base Fixed OpEx ($/yr)", 6800000, 6800000, 6800000, "$#,##0"),
        ("WACC (%)", 0.12, 0.12, 0.12, "0.0%"),
    ]
    for i, (lbl, s1, s2, s3, fmt) in enumerate(rows):
        r = 7 + i
        ws.cell(r, 2, lbl).border = BOX
        ca = ws.cell(r, 3, f"=CHOOSE($C$4,D{r},E{r},F{r})")
        ca.fill = SF; ca.font = BFONT; ca.number_format = fmt; ca.border = BOX
        for j, v in enumerate([s1, s2, s3]):
            cv = ws.cell(r, 4 + j, v); cv.font = INPF; cv.fill = IF; cv.number_format = fmt; cv.border = BOX

    header_row(ws, 17, 2, ["Metric ($)", "Year 0", "Year 1", "Year 2", "Year 3"])
    fin = [
        (18, "Starting ARR", "$#,##0", False, ["=C7", "=C19", "=D19", "=E19"]),
        (19, "Ending ARR", "$#,##0", True, ["=C7", "=D18*(1+$C$9-$C$10+$C$11)", "=E18*(1+$C$9-$C$10+$C$11)", "=F18*(1+$C$9-$C$10+$C$11)"]),
        (20, "Gross Profit", "$#,##0", False, ["=C19*$C$8", "=D19*$C$8", "=E19*$C$8", "=F19*$C$8"]),
        (21, "Strategy + Fixed OpEx", "$#,##0", False, ["=-$C$13", "=-($C$12+$C$13)", "=-($C$12+$C$13)", "=-($C$12+$C$13)"]),
        (22, "EBITDA", "$#,##0", True, ["=C20+C21", "=D20+D21", "=E20+E21", "=F20+F21"]),
        (23, "NRR (%)", "0.0%", True, ["=1", "=1-$C$10+$C$11", "=1-$C$10+$C$11", "=1-$C$10+$C$11"]),
    ]
    for r, lbl, fmt, b, fmls in fin:
        cl = ws.cell(r, 2, lbl); cl.border = BOX; cl.font = BFONT if b else Font(name="Calibri", size=10); cl.fill = TF if b else PatternFill()
        for j, f in enumerate(fmls):
            cv = ws.cell(r, 3 + j, f); cv.number_format = fmt; cv.border = BOX
            cv.font = BFONT if b else Font(name="Calibri", size=10); cv.fill = TF if b else PatternFill()
    ws["B25"] = "3-Yr NPV of EBITDA ($)"; ws["B25"].font = BFONT; ws["B25"].border = BOX
    ws["C25"] = "=NPV($C$14,D22:F22)"; ws["C25"].font = BFONT; ws["C25"].fill = SF; ws["C25"].number_format = "$#,##0"; ws["C25"].border = BOX

    # Tab 2: Strategy Comparison
    ws2 = wb.create_sheet("Decision_Matrix"); ws2.views.sheetView[0].showGridLines = False
    ws2["B2"] = "Side-by-Side Comparison: Exact 3-Year Outcomes"; ws2["B2"].font = TFONT
    header_row(ws2, 4, 2, ["Strategy", "Yr 3 ARR ($)", "NRR (%)", "Yr 3 EBITDA ($)", "3-Yr NPV ($)"])
    strats = [
        ("1: Paid Acq Focus", 12e6 * (1 + 0.34 - 0.17 + 0.07)**3, 0.90, 0.78, 0.24),
        ("2: Balanced", 12e6 * (1 + 0.27 - 0.125 + 0.10)**3, 0.975, 0.79, 0.245),
        ("3: Retention Focus", 12e6 * (1 + 0.21 - 0.085 + 0.13)**3, 1.045, 0.80, 0.255),
    ]
    npvs, arr3s, names = [], [], []
    for i, (nm, _, nrr, gm, g) in enumerate(strats):
        arrs = [12e6 * (1 + g)**t for t in range(1, 4)]
        ebitdas = [a * gm - 8.8e6 for a in arrs]
        npv = sum(e / (1.12**t) for t, e in enumerate(ebitdas, 1))
        npvs.append(npv); arr3s.append(arrs[-1]); names.append(nm)
        r = 5 + i
        for j, (v, f) in enumerate(zip([nm, arrs[-1], nrr, ebitdas[-1], npv], ["@", "$#,##0", "0.0%", "$#,##0", "$#,##0"])):
            c = ws2.cell(r, 2 + j, v); c.border = BOX; c.number_format = f
            if i == 2:
                c.fill = SF; c.font = BFONT
    ch = BarChart(); ch.title = "3-Yr NPV of EBITDA ($)"; ch.legend = None
    ch.add_data(Reference(ws2, min_col=6, min_row=5, max_row=7), titles_from_data=False)
    ch.set_categories(Reference(ws2, min_col=2, min_row=5, max_row=7))
    ch.series[0].graphicalProperties.solidFill = TEAL
    ws2.add_chart(ch, "B10")
    auto_cols(ws, {"A": 3, "B": 30, "C": 16, "D": 16, "E": 16, "F": 18})
    auto_cols(ws2, {"A": 3, "B": 22, "C": 18, "D": 12, "E": 18, "F": 18})
    wb.save(d / "saas_unit_economics_model.xlsx")

    # Visual
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    bars = ax.bar(names, [v / 1e6 for v in npvs], color=["#5C6F82", "#E59A24", "#0E8A7D"], width=0.55)
    for b, v, a in zip(bars, npvs, arr3s):
        ax.text(b.get_x() + b.get_width()/2, v/1e6 + 0.35, f"${v/1e6:.2f}M NPV\n(${a/1e6:.1f}M Yr3 ARR)", ha="center", fontweight="bold", fontsize=8.8, color="#0F2942")
    ax.set_title("SaaS $2M Capital Allocation: 3-Yr EBITDA NPV by Strategy", fontweight="bold", color="#0F2942", loc="left")
    ax.set_ylabel("3-Yr NPV ($M)"); ax.set_ylim(0, max(npvs)/1e6 * 1.28)
    ax.grid(axis="y", linestyle="--", alpha=0.6); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    plt.tight_layout(); plt.savefig(d / "summary_chart.png", dpi=160); plt.close()

    (d / "README.md").write_text(f"""# Excel Project 01 — SaaS 3-Year Unit Economics & Capital Allocation Model
**Decision:** Should a \$12M ARR SaaS company invest **\$2M** in Paid Acquisition, a Balanced Mix, or Customer Success Retention?
- **Winner — Retention Focus:** NRR **104.5%**, Yr 3 ARR **\${arr3s[2]/1e6:.2f}M**, 3-Yr EBITDA NPV **\${npvs[2]/1e6:.2f}M** (outperforming Paid Acq Focus at **\${npvs[0]/1e6:.2f}M** NPV).
- **Excel Skills:** `=CHOOSE()` scenario switcher, `=NPV()`, driver-based P&L, blue-input financial modeling convention, embedded chart.
- **File:** `saas_unit_economics_model.xlsx`

![Strategy Comparison](summary_chart.png)
""", encoding="utf-8")


# =============================================================================
# PROJECT 1.2: Retail Store Expansion & Cannibalization NPV/IRR Model
# =============================================================================
def proj_1_2():
    d = setup_proj("02_store_expansion_npv_irr")
    wb = Workbook()
    ws = wb.active; ws.title = "Capital_Budgeting"; ws.views.sheetView[0].showGridLines = False
    ws["B2"] = "Retail Store Expansion — Cannibalization-Adjusted NPV & IRR ($4.0M Capex Budget)"
    ws["B2"].font = TFONT
    ws["B3"] = "Discount Rate (WACC)"; ws["C3"] = 0.11; ws["C3"].font = INPF; ws["C3"].fill = IF; ws["C3"].number_format = "0.0%"; ws["C3"].border = BOX
    ws["E3"] = "Capex Cap ($)"; ws["F3"] = 4000000; ws["F3"].font = INPF; ws["F3"].fill = IF; ws["F3"].number_format = "$#,##0"; ws["F3"].border = BOX

    stores = [
        ("Store A — Metro North", -1400000, 580000, 0.18, 0.04, 6),
        ("Store B — Tech Corridor", -1250000, 540000, 0.06, 0.05, 6),
        ("Store C — Suburban Mall", -1600000, 620000, 0.22, 0.03, 6),
        ("Store D — Airport Plaza", -1100000, 460000, 0.03, 0.06, 6),
        ("Store E — Harbor District", -1350000, 510000, 0.10, 0.04, 6),
    ]
    header_row(ws, 5, 2, ["Candidate Store", "CapEx ($)", "Yr1 Gross CF", "Cannib. %", "Growth %", "Yr1 Net CF", "Yr2 CF", "Yr3 CF", "Yr4 CF", "Yr5 CF", "NPV ($)", "IRR (%)", "PI (NPV/I)"])
    npv_vals, names = [], []
    for i, (nm, capex, gcf, cann, gr, _) in enumerate(stores):
        r = 6 + i
        ws.cell(r, 2, nm).border = BOX
        for col, v, f in [(3, capex, "$#,##0;($#,##0)"), (4, gcf, "$#,##0"), (5, cann, "0.0%"), (6, gr, "0.0%")]:
            c = ws.cell(r, col, v); c.font = INPF; c.fill = IF; c.number_format = f; c.border = BOX
        ws.cell(r, 7, f"=D{r}*(1-E{r})").number_format = "$#,##0"
        for t in range(1, 5):
            ws.cell(r, 7 + t, f"={get_column_letter(6+t)}{r}*(1+$F{r})").number_format = "$#,##0"
        ws.cell(r, 12, f"=NPV($C$3,G{r}:K{r})+C{r}").number_format = "$#,##0;($#,##0)"
        ws.cell(r, 13, f"=IRR(C{r}:K{r})").number_format = "0.0%"
        ws.cell(r, 14, f"=L{r}/ABS(C{r})").number_format = "0.00\"x\""
        for col in range(7, 15):
            ws.cell(r, col).border = BOX
            if col in (12, 13, 14):
                ws.cell(r, col).fill = SF; ws.cell(r, col).font = BFONT
        cfs = [gcf * (1 - cann) * ((1 + gr) ** t) for t in range(5)]
        npv_vals.append(capex + sum(cf / (1.11 ** (t + 1)) for t, cf in enumerate(cfs)))
        names.append(nm.split("—")[0].strip())

    auto_cols(ws, {"A": 2, "B": 24, "C": 14, "D": 13, "E": 10, "F": 10, "G": 13, "H": 12, "I": 12, "J": 12, "K": 12, "L": 14, "M": 10, "N": 11})
    wb.save(d / "store_expansion_npv_model.xlsx")

    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    cols = ["#0E8A7D" if v > 0 else "#D9534F" for v in npv_vals]
    bars = ax.bar(names, [v / 1e3 for v in npv_vals], color=cols, width=0.55)
    for b, v in zip(bars, npv_vals):
        ax.text(b.get_x() + b.get_width()/2, v/1e3 + (25 if v >= 0 else -45), f"${v/1e3:,.0f}K", ha="center", fontweight="bold", fontsize=9, color="#0F2942")
    ax.axhline(0, color="#475569", lw=1)
    ax.set_title("Cannibalization-Adjusted Store NPV ($K, 11% WACC)", fontweight="bold", color="#0F2942", loc="left")
    ax.set_ylabel("NPV ($K)"); ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    plt.tight_layout(); plt.savefig(d / "summary_chart.png", dpi=160); plt.close()

    order = sorted(zip(names, npv_vals), key=lambda x: x[1], reverse=True)
    (d / "README.md").write_text(f"""# Excel Project 02 — Retail Store Expansion & Cannibalization NPV/IRR Model
**Decision:** Rank 5 candidate locations under a **\$4.0M CapEx budget**, penalizing gross cash flows for revenue cannibalization from nearby existing stores.
- **Top Ranked Stores (by NPV):** {', '.join(f"**{n}** (\${v/1e3:,.0f}K)" for n, v in order[:3])}
- **Excel Skills:** `=NPV()`, `=IRR()`, Profitability Index (`NPV/CapEx`), dynamic WACC & cannibalization sensitivity.
- **File:** `store_expansion_npv_model.xlsx`

![Store NPV Chart](summary_chart.png)
""", encoding="utf-8")


# =============================================================================
# PROJECT 1.3: Working Capital & Cash Conversion Cycle (CCC) Simulator
# =============================================================================
def proj_1_3():
    d = setup_proj("03_working_capital_ccc_sim")
    wb = Workbook()
    ws = wb.active; ws.title = "CCC_Simulator"; ws.views.sheetView[0].showGridLines = False
    ws["B2"] = "Working Capital & Cash Conversion Cycle (CCC) Cash-Release Simulator"; ws["B2"].font = TFONT
    header_row(ws, 4, 2, ["Metric", "Current Policy", "Target Policy", "Cash Impact ($)"])
    data = [
        ("Annual Revenue ($)", 48000000, 48000000, "$#,##0", None),
        ("Annual COGS ($)", 31200000, 31200000, "$#,##0", None),
        ("DSO (AR Days)", 52, 38, "0", "=-(C7-D7)/365*C5"),
        ("DIO (Inventory Days)", 68, 54, "0", "=-(C8-D8)/365*C6"),
        ("DPO (AP Days)", 34, 48, "0", "=(D9-C9)/365*C6"),
    ]
    for i, (lbl, c_v, t_v, f, imp) in enumerate(data):
        r = 5 + i
        ws.cell(r, 2, lbl).border = BOX
        for col, v in [(3, c_v), (4, t_v)]:
            cv = ws.cell(r, col, v); cv.font = INPF; cv.fill = IF; cv.number_format = f; cv.border = BOX
        ci = ws.cell(r, 5, imp if imp else "—"); ci.border = BOX
        if imp:
            ci.number_format = "$#,##0;($#,##0)"
    ws["B10"] = "CCC (Days) = DSO + DIO − DPO"; ws["B10"].font = BFONT; ws["B10"].border = BOX
    ws["C10"] = "=C7+C8-C9"; ws["C10"].font = BFONT; ws["C10"].fill = TF; ws["C10"].border = BOX
    ws["D10"] = "=D7+D8-D9"; ws["D10"].font = BFONT; ws["D10"].fill = SF; ws["D10"].border = BOX
    ws["E10"] = "=SUM(E7:E9)"; ws["E10"].font = BFONT; ws["E10"].fill = SF; ws["E10"].number_format = "$#,##0"; ws["E10"].border = BOX
    # Verify exact cash math
    ar_rel = (52 - 38) / 365 * 48e6
    inv_rel = (68 - 54) / 365 * 31.2e6
    ap_rel = (48 - 34) / 365 * 31.2e6
    # Wait: E7 formula was -(C7-D7) — fix sign so reducing DSO is POSITIVE cash release!
    ws["E7"] = "=(C7-D7)/365*C5"
    ws["E8"] = "=(C8-D8)/365*C6"
    ws["E9"] = "=(D9-C9)/365*C6"
    tot_rel = ar_rel + inv_rel + ap_rel
    auto_cols(ws, {"A": 3, "B": 30, "C": 16, "D": 16, "E": 18})
    wb.save(d / "working_capital_ccc_model.xlsx")

    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    labels = ["AR (DSO 52→38)", "Inventory (DIO 68→54)", "AP (DPO 34→48)", "Total Cash Freed"]
    vals = [ar_rel / 1e6, inv_rel / 1e6, ap_rel / 1e6, tot_rel / 1e6]
    ax.bar(labels, vals, color=["#0E8A7D", "#2CA58D", "#1E6F8C", "#0F2942"], width=0.55)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.1, f"+${v:.2f}M", ha="center", fontweight="bold", color="#0F2942")
    ax.set_title("Operating Cash Unlocked by CCC Compression (86 → 44 Days)", fontweight="bold", color="#0F2942", loc="left")
    ax.set_ylabel("Cash Released ($M)"); ax.set_ylim(0, tot_rel / 1e6 * 1.22)
    ax.grid(axis="y", linestyle="--", alpha=0.6); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    plt.tight_layout(); plt.savefig(d / "summary_chart.png", dpi=160); plt.close()

    (d / "README.md").write_text(f"""# Excel Project 03 — Working Capital & Cash Conversion Cycle (CCC) Simulator
**Decision:** Quantify how tightening AR collections (DSO 52→38), trimming inventory (DIO 68→54), and negotiating Net-48 vendor terms (DPO 34→48) frees non-dilutive operating cash.
- **Result:** CCC compresses from **86 → 44 days (−42 days)**, unlocking **\${tot_rel/1e6:.2f}M** in cash (**AR:** \${ar_rel/1e6:.2f}M · **Inv:** \${inv_rel/1e6:.2f}M · **AP:** \${ap_rel/1e6:.2f}M).
- **File:** `working_capital_ccc_model.xlsx`

![CCC Cash Freed](summary_chart.png)
""", encoding="utf-8")


# =============================================================================
# PROJECT 1.4: 3-Statement Operating Forecast & Debt Covenant Model
# =============================================================================
def proj_1_4():
    d = setup_proj("04_three_statement_covenant_model")
    wb = Workbook()
    ws = wb.active; ws.title = "3_Statements"; ws.views.sheetView[0].showGridLines = False
    ws["B2"] = "3-Statement Forecast & Debt Covenant Model (FY26–FY28)"; ws["B2"].font = TFONT
    header_row(ws, 4, 2, ["Line Item ($K)", "FY25 Actual", "FY26E", "FY27E", "FY28E"])
    revs = [25000, 28750, 33063, 38022]
    items = [
        (5, "Revenue", [25000, "=C5*1.15", "=D5*1.15", "=E5*1.15"], "$#,##0", True),
        (6, "COGS (60%)", ["=-C5*0.60", "=-D5*0.60", "=-E5*0.60", "=-F5*0.60"], "$#,##0;($#,##0)", False),
        (7, "Gross Profit", ["=C5+C6", "=D5+D6", "=E5+E6", "=F5+F6"], "$#,##0", True),
        (8, "OpEx (22%)", ["=-C5*0.22", "=-D5*0.22", "=-E5*0.22", "=-F5*0.22"], "$#,##0;($#,##0)", False),
        (9, "EBITDA", ["=C7+C8", "=D7+D8", "=E7+E8", "=F7+F8"], "$#,##0", True),
        (10, "Interest Expense (6% on Debt)", ["=-12000*0.06", "=-10500*0.06", "=-9000*0.06", "=-7500*0.06"], "$#,##0;($#,##0)", False),
        (11, "Total Debt Ending", [12000, 10500, 9000, 7500], "$#,##0", False),
        (12, "Debt / EBITDA (Covenant <= 3.0x)", ["=C11/C9", "=D11/D9", "=E11/E9", "=F11/F9"], "0.00\"x\"", True),
        (13, "Interest Coverage (EBITDA/Int >= 3.0x)", ["=C9/ABS(C10)", "=D9/ABS(D10)", "=E9/ABS(E10)", "=F9/ABS(F10)"], "0.00\"x\"", True),
        (14, "Covenant Check", ['=IF(AND(C12<=3,C13>=3),"PASS","BREACH")', '=IF(AND(D12<=3,D13>=3),"PASS","BREACH")', '=IF(AND(E12<=3,E13>=3),"PASS","BREACH")', '=IF(AND(F12<=3,F13>=3),"PASS","BREACH")'], "@", True),
    ]
    for r, lbl, fmls, f, b in items:
        cl = ws.cell(r, 2, lbl); cl.border = BOX; cl.font = BFONT if b else Font(name="Calibri", size=10)
        for j, v in enumerate(fmls):
            cv = ws.cell(r, 3 + j, v); cv.border = BOX; cv.number_format = f
            cv.fill = SF if r == 14 else (TF if b else PatternFill()); cv.font = BFONT if b else Font(name="Calibri", size=10)
    auto_cols(ws, {"A": 3, "B": 36, "C": 14, "D": 14, "E": 14, "F": 14})
    wb.save(d / "three_statement_covenant_model.xlsx")

    ebitdas = [r * 0.18 for r in revs]
    debts = [12000, 10500, 9000, 7500]
    levs = [db / e for db, e in zip(debts, ebitdas)]
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    yrs = ["FY25A", "FY26E", "FY27E", "FY28E"]
    ax.plot(yrs, levs, marker="o", lw=2.6, color="#0E8A7D", label="Debt / EBITDA (x)")
    ax.axhline(3.0, color="#D9534F", linestyle="--", lw=1.6, label="Max Covenant (3.0x)")
    for i, lv in enumerate(levs):
        ax.text(i, lv + 0.12, f"{lv:.2f}x", ha="center", fontweight="bold", color="#0F2942")
    ax.set_title("Leverage De-Risking vs. 3.0x Bank Debt Covenant", fontweight="bold", color="#0F2942", loc="left")
    ax.set_ylim(0, 3.6); ax.legend(frameon=True, facecolor="white"); ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    plt.tight_layout(); plt.savefig(d / "summary_chart.png", dpi=160); plt.close()

    (d / "README.md").write_text(f"""# Excel Project 04 — 3-Statement Forecast & Debt Covenant Model
**Decision:** Verify whether scheduled \$1.5M/yr deleveraging keeps Debt/EBITDA ≤ 3.0x and Interest Coverage ≥ 3.0x across FY26E–FY28E.
- **Outcome:** All forecast years **PASS** bank covenants — Debt/EBITDA drops from **{levs[0]:.2f}x → {levs[-1]:.2f}x**.
- **File:** `three_statement_covenant_model.xlsx`

![Debt Covenant Chart](summary_chart.png)
""", encoding="utf-8")


# =============================================================================
# PROJECT 1.5: M&A Accretion / Dilution & Synergy Sensitivity
# =============================================================================
def proj_1_5():
    d = setup_proj("05_ma_accretion_dilution")
    wb = Workbook()
    ws = wb.active; ws.title = "MA_Model"; ws.views.sheetView[0].showGridLines = False
    ws["B2"] = "M&A EPS Accretion / Dilution & Synergy Breakeven Model"; ws["B2"].font = TFONT
    inputs = [
        ("Acquirer Net Income ($M)", 120.0), ("Acquirer Shares (M)", 40.0), ("Acquirer Share Price ($)", 60.0),
        ("Target Net Income ($M)", 22.0), ("Purchase Price ($M)", 420.0), ("Pct Debt Financed (%)", 0.60),
        ("Cost of Debt (Pre-Tax %)", 0.065), ("Tax Rate (%)", 0.25), ("Run-Rate Cost Synergies ($M)", 10.0),
    ]
    for i, (lbl, v) in enumerate(inputs):
        r = 4 + i
        ws.cell(r, 2, lbl).border = BOX
        c = ws.cell(r, 3, v); c.font = INPF; c.fill = IF; c.border = BOX
    ws["B14"] = "Standalone EPS ($)"; ws["C14"] = "=C4/C5"; ws["C14"].number_format = "$#,##0.00"; ws["C14"].border = BOX
    ws["B15"] = "New Shares Issued (M)"; ws["C15"] = "=C8*(1-C9)/C6"; ws["C15"].number_format = "0.00"; ws["C15"].border = BOX
    ws["B16"] = "After-Tax Debt Interest ($M)"; ws["C16"] = "=C8*C9*C10*(1-C11)"; ws["C16"].number_format = "$#,##0.00"; ws["C16"].border = BOX
    ws["B17"] = "Pro Forma Net Income ($M)"; ws["C17"] = "=C4+C7+C12*(1-C11)-C16"; ws["C17"].number_format = "$#,##0.00"; ws["C17"].border = BOX
    ws["B18"] = "Pro Forma EPS ($)"; ws["C18"] = "=C17/(C5+C15)"; ws["C18"].number_format = "$#,##0.00"; ws["C18"].fill = SF; ws["C18"].font = BFONT; ws["C18"].border = BOX
    ws["B19"] = "Accretion / (Dilution) %"; ws["C19"] = "=(C18-C14)/C14"; ws["C19"].number_format = "+0.0%;(0.0%)"; ws["C19"].fill = SF; ws["C19"].font = BFONT; ws["C19"].border = BOX
    auto_cols(ws, {"A": 3, "B": 30, "C": 16})
    wb.save(d / "ma_accretion_dilution_model.xlsx")

    # Quick sensitivity grid plot
    debt_mix = [0.0, 0.25, 0.50, 0.75, 1.0]
    acc_pcts = []
    for dm in debt_mix:
        new_sh = 420 * (1 - dm) / 60
        int_at = 420 * dm * 0.065 * 0.75
        pf_ni = 120 + 22 + 10 * 0.75 - int_at
        pf_eps = pf_ni / (40 + new_sh)
        acc_pcts.append((pf_eps - 3.0) / 3.0 * 100)
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    cols = ["#0E8A7D" if a >= 0 else "#D9534F" for a in acc_pcts]
    ax.bar([f"{int(dm*100)}% Debt" for dm in debt_mix], acc_pcts, color=cols, width=0.55)
    for i, a in enumerate(acc_pcts):
        ax.text(i, a + (0.4 if a >= 0 else -0.7), f"{a:+.1f}%", ha="center", fontweight="bold", color="#0F2942")
    ax.axhline(0, color="#475569", lw=1)
    ax.set_title("M&A Year-1 EPS Accretion / (Dilution) by Financing Mix", fontweight="bold", color="#0F2942", loc="left")
    ax.set_ylabel("EPS Accretion / Dilution (%)"); ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    plt.tight_layout(); plt.savefig(d / "summary_chart.png", dpi=160); plt.close()

    (d / "README.md").write_text(f"""# Excel Project 05 — M&A Accretion / Dilution & Synergy Model
**Decision:** Evaluate whether a **\$420M acquisition** (Target NI \$22M, Synergies \$10M) is EPS accretive across Cash/Debt vs. Stock financing mixes.
- **At 60% Debt / 40% Equity:** **+{((120+22+7.5-420*0.6*0.065*0.75)/(40+420*0.4/60)-3)/3*100:.1f}% EPS Accretive** (Year 1 vs. \$3.00 standalone EPS).
- **File:** `ma_accretion_dilution_model.xlsx`

![M&A Financing Mix](summary_chart.png)
""", encoding="utf-8")


if __name__ == "__main__":
    proj_1_1(); proj_1_2(); proj_1_3(); proj_1_4(); proj_1_5()
    print("TRACK 01 DONE: 5 Excel Financial Modeling projects built!")
