WITH seg AS (
  SELECT Contract, PaymentMethod, COUNT(*) AS accounts,
         SUM(churn_flag) AS churned,
         ROUND(SUM(CASE WHEN churn_flag=1 THEN MonthlyCharges ELSE 0 END),2) AS churned_mrr
  FROM customers GROUP BY Contract, PaymentMethod
)
SELECT Contract, PaymentMethod, accounts, churned,
       ROUND(100.0*churned/accounts,1) AS churn_pct, churned_mrr,
       ROUND(100.0*SUM(churned_mrr) OVER (ORDER BY churned_mrr DESC) / SUM(churned_mrr) OVER (),1) AS cum_share_pct
FROM seg ORDER BY churned_mrr DESC;