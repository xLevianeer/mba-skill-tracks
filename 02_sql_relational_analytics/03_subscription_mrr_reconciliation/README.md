# SQL Project — Subscription Billing Reconciliation & NRR/GRR Audit

**Business Problem:** Verify MRR bridge identity (Start + New + Exp + Contraction + Churn = End) and flag variance > $0.05.
**SQL Skills:** Financial reconciliation logic, CASE auditing, SaaS NRR/GRR metrics
**Rows Returned:** `24`

## Result Preview (Top 10 Rows)
```
period_month  starting_mrr   new_mrr  expansion_mrr  contraction_mrr  churned_mrr  ending_mrr  recon_diff  monthly_nrr_pct  monthly_grr_pct audit_status
     2024-01          0.00 300839.13           0.00             0.00         0.00   300839.13         0.0           100.00           100.00   RECONCILED
     2024-02     300839.13   7139.24          74.92           -93.29         0.00   307960.00         0.0            99.99            99.97   RECONCILED
     2024-03     307960.00   8308.16          76.34           -92.65         0.00   316251.85         0.0            99.99            99.97   RECONCILED
     2024-04     316251.85   6457.64          86.06           -94.16     -6941.05   315760.34         0.0            97.80            97.78   RECONCILED
     2024-05     315760.34   6850.22          83.97           -91.40     -6286.80   316316.33        -0.0            98.01            97.98   RECONCILED
     2024-06     316316.33   5289.58          89.80           -79.84     -7696.36   313919.51         0.0            97.57            97.54   RECONCILED
     2024-07     313919.51   8061.59          84.41           -82.94     -7179.72   314802.85         0.0            97.71            97.69   RECONCILED
     2024-08     314802.85   7238.58          87.53           -85.21     -4616.62   317427.13         0.0            98.53            98.51   RECONCILED
     2024-09     317427.13   7193.50          82.28           -85.31     -6341.84   318275.76         0.0            98.00            97.98   RECONCILED
     2024-10     318275.76   6651.85          77.29           -83.69     -6966.38   317954.83        -0.0            97.81            97.78   RECONCILED
```

Files: `analytics.db`, `query.sql`, `output.csv`
