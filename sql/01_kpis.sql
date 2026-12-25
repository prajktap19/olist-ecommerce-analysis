SELECT COUNT(*) AS orders, COUNT(DISTINCT customer) AS customers,
       ROUND(SUM(revenue)) AS revenue_brl,
       ROUND(AVG(revenue), 2) AS aov_brl,
       ROUND(AVG(delivery_days), 1) AS avg_delivery_days,
       ROUND(100.0 * AVG(late), 2) AS late_pct,
       ROUND(AVG(score), 2) AS avg_review
FROM delivered;
