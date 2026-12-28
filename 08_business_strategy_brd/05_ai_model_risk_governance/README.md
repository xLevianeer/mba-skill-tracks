# Enterprise AI & ML Model Risk Governance Framework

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
