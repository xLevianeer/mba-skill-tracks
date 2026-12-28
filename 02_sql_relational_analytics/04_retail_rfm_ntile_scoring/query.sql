WITH cust AS (
  SELECT "Customer ID" AS cid,
         ROUND(julianday('2016-01-01') - julianday(MAX("Order Date")),0) AS recency_days,
         COUNT(DISTINCT "Order ID") AS frequency,
         ROUND(SUM(Sales),2) AS monetary
  FROM orders GROUP BY "Customer ID"
),
scored AS (
  SELECT cid, recency_days, frequency, monetary,
         NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
         NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
         NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
  FROM cust
)
SELECT CASE WHEN r_score>=4 AND f_score>=4 AND m_score>=4 THEN 'Champions'
            WHEN f_score>=4 THEN 'Loyal Customers'
            WHEN r_score<=2 AND m_score>=3 THEN 'At-Risk High Value'
            WHEN r_score<=2 THEN 'Hibernating'
            ELSE 'Core Regulars' END AS segment,
       COUNT(*) AS customers,
       ROUND(AVG(recency_days),1) AS avg_recency,
       ROUND(AVG(frequency),1) AS avg_orders,
       ROUND(SUM(monetary),2) AS total_sales
FROM scored GROUP BY segment ORDER BY total_sales DESC;