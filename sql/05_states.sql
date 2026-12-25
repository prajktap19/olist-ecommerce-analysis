SELECT state, COUNT(*) AS orders, ROUND(AVG(delivery_days), 1) AS avg_delivery_days,
       ROUND(100.0 * AVG(late), 1) AS late_pct, ROUND(AVG(score), 2) AS avg_review
FROM delivered GROUP BY state HAVING COUNT(*) >= 500 ORDER BY late_pct DESC;
