WITH seq AS (
  SELECT h.opp_id, h.stage, h.stage_order, h.entered_date,
         LAG(h.entered_date) OVER (PARTITION BY h.opp_id ORDER BY h.stage_order) AS prev_date,
         o.deal_value
  FROM stage_history h JOIN opportunities o ON h.opp_id = o.opp_id
)
SELECT stage, stage_order, COUNT(*) AS deals_reached,
       ROUND(AVG(CASE WHEN prev_date IS NOT NULL THEN julianday(entered_date) - julianday(prev_date) END),1) AS avg_days_from_prev,
       ROUND(SUM(deal_value)/1000000.0,2) AS pipeline_value_m,
       ROUND(100.0*COUNT(*)/FIRST_VALUE(COUNT(*)) OVER (ORDER BY stage_order),1) AS pct_of_mql
FROM seq GROUP BY stage, stage_order ORDER BY stage_order;