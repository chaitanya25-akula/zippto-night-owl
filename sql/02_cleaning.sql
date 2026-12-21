-- Remove test orders and null order_id
SELECT *
FROM raw_orders
WHERE order_id IS NOT NULL
  AND LOWER(customer_name) NOT LIKE '%test%';

  -- Keep only one row per order_id
SELECT *
FROM (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY order_id
               ORDER BY order_id
           ) AS rn
    FROM raw_orders
) t
WHERE rn = 1;