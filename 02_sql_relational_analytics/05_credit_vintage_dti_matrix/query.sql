WITH banded AS (
  SELECT loan_grade, loan_amnt, loan_status,
         CASE WHEN loan_percent_income < 0.15 THEN 'Low_DTI_<15%'
              WHEN loan_percent_income < 0.30 THEN 'Mid_DTI_15-29%'
              ELSE 'High_DTI_30%+' END AS dti_tier
  FROM loans
)
SELECT loan_grade, dti_tier, COUNT(*) AS loans,
       ROUND(SUM(loan_amnt)/1000000.0,2) AS exposure_m,
       ROUND(100.0*AVG(loan_status),2) AS default_rate_pct,
       ROUND(SUM(CASE WHEN loan_status=1 THEN loan_amnt ELSE 0 END)/1000000.0,2) AS defaulted_dollars_m,
       RANK() OVER (ORDER BY AVG(loan_status) DESC) AS risk_rank
FROM banded GROUP BY loan_grade, dti_tier HAVING COUNT(*) >= 50 ORDER BY risk_rank;