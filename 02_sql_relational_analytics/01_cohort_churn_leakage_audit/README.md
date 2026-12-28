# SQL Project — Subscription Churn & Revenue Leakage Audit

**Business Problem:** Rank contract x payment pockets by lost MRR and cumulative Pareto share of churn loss.
**SQL Skills:** CTEs, running Pareto SUM() OVER(), revenue-weighted churn
**Rows Returned:** `12`

## Result Preview (Top 10 Rows)
```
      Contract             PaymentMethod  accounts  churned  churn_pct  churned_mrr  cum_share_pct
Month-to-month          Electronic check      1850      994       53.7     77315.60           55.6
Month-to-month Bank transfer (automatic)       589      201       34.1     15151.95           66.5
Month-to-month              Mailed check       893      282       31.6     15044.40           77.3
Month-to-month   Credit card (automatic)       543      178       32.8     13335.15           86.9
      One year          Electronic check       347       64       18.4      5826.80           91.0
      One year   Credit card (automatic)       398       41       10.3      3544.65           93.6
      One year Bank transfer (automatic)       391       38        9.7      3127.15           95.8
      Two year Bank transfer (automatic)       564       19        3.4      1812.80           97.1
      One year              Mailed check       337       23        6.8      1619.85           98.3
      Two year          Electronic check       168       13        7.7      1146.35           99.1
```

Files: `analytics.db`, `query.sql`, `output.csv`
