# SQL Project — Credit Portfolio Risk Matrix & Exposure Concentration

**Business Problem:** Rank Loan Grade x DTI bands by default rate and share of defaulted dollars across $312M exposure.
**SQL Skills:** Conditional aggregation, RANK() OVER(), dollar-weighted risk audit
**Rows Returned:** `18`

## Result Preview (Top 10 Rows)
```
loan_grade       dti_tier  loans  exposure_m  default_rate_pct  defaulted_dollars_m  risk_rank
         E  High_DTI_30%+    205        3.64             83.90                 3.00          1
         F  High_DTI_30%+     54        1.15             81.48                 0.93          2
         D  High_DTI_30%+    618       10.66             80.10                 8.25          3
         F Mid_DTI_15-29%    106        1.65             73.58                 1.14          4
         C  High_DTI_30%+    821       12.14             69.67                 8.14          5
         B  High_DTI_30%+   1527       24.24             60.38                13.62          6
         E   Low_DTI_<15%    328        2.57             59.45                 1.38          7
         F   Low_DTI_<15%     81        0.75             59.26                 0.43          8
         E Mid_DTI_15-29%    431        6.25             58.93                 3.44          9
         D Mid_DTI_15-29%   1601       19.35             56.65                10.22         10
```

Files: `analytics.db`, `query.sql`, `output.csv`
