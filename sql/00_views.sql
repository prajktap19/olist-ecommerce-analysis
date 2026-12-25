CREATE INDEX idx_items_order ON items (order_id);
CREATE INDEX idx_reviews_order ON reviews (order_id);
CREATE INDEX idx_customers ON customers (customer_id);

-- One row per delivered order, Jan 2017 to Aug 2018 (the months with steady coverage)
CREATE VIEW delivered AS
WITH i AS (SELECT order_id, SUM(price) AS revenue FROM items GROUP BY order_id),
     r AS (SELECT order_id, AVG(review_score) AS score FROM reviews GROUP BY order_id)
SELECT o.order_id, c.customer_unique_id AS customer, c.customer_state AS state,
       o.order_purchase_timestamp AS purchased_at,
       substr(o.order_purchase_timestamp, 1, 7) AS month,
       i.revenue, r.score,
       julianday(o.order_delivered_customer_date) - julianday(o.order_purchase_timestamp) AS delivery_days,
       date(o.order_delivered_customer_date) > date(o.order_estimated_delivery_date) AS late
FROM orders o
JOIN customers c USING (customer_id)
JOIN i USING (order_id)
LEFT JOIN r USING (order_id)
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_purchase_timestamp >= '2017-01-01'
  AND o.order_purchase_timestamp < '2018-09-01';
