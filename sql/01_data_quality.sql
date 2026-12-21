-- 01: Data Quality Checks

-- Total orders
SELECT COUNT(*) AS total_orders
FROM raw_orders;

-- Duplicate order_id
SELECT COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_order_ids
FROM raw_orders;

-- Test orders
SELECT COUNT(*) AS test_orders
FROM raw_orders
WHERE LOWER(customer_name) LIKE '%test%';