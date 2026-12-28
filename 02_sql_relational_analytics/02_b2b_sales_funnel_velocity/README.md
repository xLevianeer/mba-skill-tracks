# SQL Project — B2B Sales Funnel Velocity & Bottleneck Diagnostic

**Business Problem:** Compute stage-to-stage progression lag (days) and deal value surviving each CRM funnel stage.
**SQL Skills:** LAG(), FIRST_VALUE(), julianday() duration, multi-table JOINs
**Rows Returned:** `5`

## Result Preview (Top 10 Rows)
```
      stage  stage_order  deals_reached  avg_days_from_prev  pipeline_value_m  pct_of_mql
        MQL            1            400                 NaN             38.29       100.0
        SQL            2            269                16.0             25.63        67.3
   Proposal            3            154                15.3             14.99        38.5
Negotiation            4             95                15.7              8.77        23.8
 Closed_Won            5             65                16.4              5.82        16.3
```

Files: `analytics.db`, `query.sql`, `output.csv`
