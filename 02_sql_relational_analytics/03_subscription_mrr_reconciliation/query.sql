SELECT period_month, starting_mrr, new_mrr, expansion_mrr, contraction_mrr, churned_mrr, ending_mrr,
       ROUND((starting_mrr + new_mrr + expansion_mrr + contraction_mrr + churned_mrr) - ending_mrr, 4) AS recon_diff,
       monthly_nrr_pct, monthly_grr_pct,
       CASE WHEN ABS((starting_mrr + new_mrr + expansion_mrr + contraction_mrr + churned_mrr) - ending_mrr) > 0.05
            THEN 'INVESTIGATE' ELSE 'RECONCILED' END AS audit_status
FROM mrr_waterfall ORDER BY period_month;