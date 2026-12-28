# BRD & Analytics Tracking Spec — BNPL Checkout Launch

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
