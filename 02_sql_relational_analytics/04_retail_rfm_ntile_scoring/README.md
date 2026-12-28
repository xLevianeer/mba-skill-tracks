# SQL Project — Retail RFM Customer Segmentation (NTILE Quintiles)

**Business Problem:** Score 793 customers on Recency, Frequency, and Monetary value using SQL NTILE(5) window functions.
**SQL Skills:** NTILE(5) window scoring, multi-CTE RFM segmentation, CASE bucketing
**Rows Returned:** `5`

## Result Preview (Top 10 Rows)
```
           segment  customers  avg_recency  avg_orders  total_sales
   Loyal Customers        204        117.5         8.7    344255.98
         Champions        112         24.0         9.1    304804.90
     Core Regulars        243         44.3         5.0    265041.16
At-Risk High Value         87        323.7         4.9    139509.34
       Hibernating        147        351.2         4.0     46249.79
```

Files: `analytics.db`, `query.sql`, `output.csv`
