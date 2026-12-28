"""
Track 08 — Business Requirements, Strategy & Executive Storytelling (5 MBA Packs)
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent / "08_business_strategy_brd"

DOCS = {
    "01_bnpl_checkout_brd": ("BNPL Checkout Launch — End-to-End BRD & Analytics Spec", """# BRD & Analytics Tracking Spec — BNPL Checkout Launch

## 1. Executive Summary & Objective
Launch Buy-Now-Pay-Later (4 interest-free installments) at checkout to lift AOV by **+12%** and checkout conversion by **+1.5 pp** while keeping default chargeback exposure ≤ **2.8%**.

## 2. Stakeholder Map & RACI
| Function | Role | Responsibility |
|---|---|---|
| VP Product | A | Owns launch Go/No-Go & KPI targets |
| Checkout Eng | R | Integrates BNPL SDK & event schema |
| Risk / Finance | C | Approves MDR fee (3.9%) & credit guardrails |
| Analytics | R | Instrumentation QA, A/B readout, weekly board pack |
| Legal / Compliance | C | TILA/disclosure copy approval |

## 3. Event Tracking Schema & KPIs
- `bnpl_impression` → `bnpl_selected` → `bnpl_approved` → `order_completed`
- **Primary KPI:** Incremental Gross Profit per 1,000 Checkout Sessions (net of 3.9% MDR fee).
- **Guardrails:** Return rate delta ≤ +0.5 pp; Page load latency ≤ +150 ms; Complaint ticket rate flat.

## 4. Acceptance Criteria & Rollout
- **Phase 1 (Weeks 1–2):** 10% ramp A/B test checking SRM (`p ≥ 0.01`).
- **Phase 2 (Weeks 3–4):** Full rollout only if 95% CI lower bound on Net GP/1K > \$0.
"""),
    "02_mece_kpi_tree_diagnostic": ("MECE KPI Metric Tree & Root-Cause Diagnostic Memo", """# MECE KPI Tree & Margin Erosion Diagnostic Memo

**Symptom:** *FY2015 Revenue rose +14.6% YoY (\$312K → \$358K), yet Gross Margin fell −89 bps (13.39% → 12.50%).*

```mermaid
flowchart TD
    GP["Gross Profit Delta (+$2.9K, -89 bps)"] --> VOL["Volume (+$12.1K)"]
    GP --> MIX["Category Mix (+$1.2K)"]
    GP --> PRC["Price / Discount (-$4.4K)"]
    GP --> CST["Unit Cost / Freight (-$6.0K)"]
    PRC --> D20["Discounts >20% (92-100% Red Lines)"]
    CST --> FRN["Tables & Bookcases Freight Drag"]
```

## Top 3 Levers & 90-Day Ownership
1. **VP Sales:** Enforce automated ERP cap at **20% max discount** (+811 bps modeled margin upside).
2. **Merchandising:** Re-cost/delist bottom **Tables** (−\$9.4K) & **Bookcases** (−\$2.0K) SKUs.
3. **Supply Chain:** Renegotiate bulky-freight contracts in South region (**7.7% margin** vs. **13.5% East**).
"""),
    "03_market_entry_tam_sam_som": ("Market Entry TAM / SAM / SOM & 12-Month GTM Plan", """# Market Entry Case — SMB AI Bookkeeping SaaS (India / Tier-1 Cities)

## 1. Bottom-Up Market Sizing
| Layer | Calculation | Value |
|---|---|---:|
| **TAM** | 12M GST-registered SMBs × \$360/yr avg SaaS ARPU | **\$4.32B** |
| **SAM** | 1.8M digitally active service/retail SMBs (Tier 1–2) × \$360/yr | **\$648M** |
| **SOM (Yr 3)** | 1.5% SAM capture (27,000 paying SMBs) × \$360/yr | **\$9.72M ARR** |

## 2. Unit Economics Hurdle Check
- **ARPU:** \$30/mo | **Gross Margin:** 80% | **Target Annual Churn:** 14%
- **LTV:** `(\$30 × 0.80 × 12) / 0.14` = **\$2,057** | **Target CAC:** ≤ **\$480** (**LTV:CAC = 4.3×**, **Payback = 20 mo**)

## 3. Phased 12-Month GTM Rollout
- **Q1 (Foundation):** Partner with 50 mid-size CA/accounting firms for channel-led beta.
- **Q2 (Validation):** Gate paid spend until Month-3 retention ≥ 86% and NPS ≥ 35.
- **Q3–Q4 (Scale):** Expand inbound SEO + GST-deadline referral loops across top 6 metros.
"""),
    "04_cx_process_map_raci_charter": ("As-Is vs. To-Be CX Automation Process Map & Charter", """# Automation Charter — Proactive Airline Delay & Bag-Claim CX

```mermaid
flowchart LR
    A["Ops Delay / Lost Bag Event"] --> B["SMS Proactive Waiver & Self-Rebook"]
    B --> C{"Self-Resolved?"}
    C -- "Yes (30-40%)" --> D["Closed — Zero Agent Handle Cost"]
    C -- "No" --> E["NLP Severity + Theme Triage"]
    E --> F["LLM Agent-Assist Drafts Cited Reply"]
```

- **Target Outcome:** Capture **\$298.6K** addressable deflection savings against **\$933.5K** modeled complaint exposure (14,640 benchmark tweets).
- **Governance:** VP CX owns SLA; Ops Lead owns `z ≥ 1.8σ` hub spike escalations; Legal sets automated voucher caps.
"""),
    "05_ai_model_risk_governance": ("Enterprise AI / Model Risk Governance Framework (SR 11-7 Style)", """# Enterprise AI & ML Model Risk Governance Framework

## 1. Purpose
Standardize validation, fairness auditing, drift monitoring, and rollback protocols for revenue-impacting ML models (Churn Propensity, Credit PD, VoC NLP).

## 2. Four-Gate Lifecycle Control
| Gate | Mandatory Evidence | Approver |
|---|---|---|
| **G1: Data & Leakage Audit** | Time-split CV, missingness log, proxy/PII exclusion | Data Lead |
| **G2: Performance & Calibration** | ROC-AUC, PR-AUC, KS, **Brier calibration curve** vs. baseline | Risk VP |
| **G3: Fairness & Policy Review** | Disparate-impact ratio ≥ 0.80 across protected groups | Compliance |
| **G4: Production Monitoring** | Monthly PSI drift (<0.20), shadow holdout (10%), kill-switch SLA | Model Owner |

## 3. Rollback Trigger Matrix
- **Amber (Alert):** PSI 0.10–0.20 or AUC drop −0.02 → investigate within 5 business days.
- **Red (Auto-Fallback):** PSI > 0.20, calibration error > 3 pp, or API p95 latency > 1s → revert to champion rule-based scorecard.
"""),
}


def main():
    for folder, (title, body) in DOCS.items():
        d = OUT / folder
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(body.strip() + "\n", encoding="utf-8")
    print("TRACK 08 DONE: 5 Business Strategy & BRD projects built!")


if __name__ == "__main__":
    main()
