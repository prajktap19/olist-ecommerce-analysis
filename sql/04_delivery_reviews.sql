SELECT CASE WHEN late THEN 'late' ELSE 'on time' END AS delivery,
       COUNT(*) AS orders, ROUND(AVG(score), 2) AS avg_review,
       ROUND(100.0 * SUM(score <= 2) / COUNT(score), 1) AS low_review_pct
FROM delivered GROUP BY late;
