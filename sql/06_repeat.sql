-- Share of customers with a second delivered order within 180 days of the first.
-- Only customers whose 180 days fit inside the data are counted.
WITH ranked AS (
    SELECT customer, purchased_at,
           ROW_NUMBER() OVER (PARTITION BY customer ORDER BY purchased_at, order_id) AS rn,
           LEAD(purchased_at) OVER (PARTITION BY customer ORDER BY purchased_at, order_id) AS next_at
    FROM delivered
)
SELECT COUNT(*) AS customers,
       SUM(next_at IS NOT NULL AND julianday(next_at) - julianday(purchased_at) <= 180) AS repeated,
       ROUND(100.0 * SUM(next_at IS NOT NULL AND julianday(next_at) - julianday(purchased_at) <= 180)
             / COUNT(*), 2) AS repeat_180d_pct
FROM ranked
WHERE rn = 1 AND date(purchased_at, '+180 days') <= '2018-08-31';
