WITH m AS (SELECT month, COUNT(*) AS orders, SUM(revenue) AS revenue FROM delivered GROUP BY month)
SELECT month, orders, ROUND(revenue) AS revenue_brl,
       ROUND(100.0 * (revenue / LAG(revenue) OVER (ORDER BY month) - 1), 1) AS growth_pct
FROM m ORDER BY month;
