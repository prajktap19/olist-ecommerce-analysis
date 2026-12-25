SELECT COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS category,
       COUNT(DISTINCT d.order_id) AS orders, ROUND(SUM(i.price)) AS revenue_brl
FROM delivered d
JOIN items i USING (order_id)
JOIN products p USING (product_id)
LEFT JOIN translation t USING (product_category_name)
GROUP BY category ORDER BY revenue_brl DESC LIMIT 10;
