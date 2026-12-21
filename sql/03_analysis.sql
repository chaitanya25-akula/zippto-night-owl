-- Orders by hour of day
SELECT
    EXTRACT(HOUR FROM order_time) AS order_hour,
    COUNT(*) AS total_orders
FROM raw_orders
GROUP BY order_hour
ORDER BY order_hour;

-- Night orders vs day orders
SELECT
    CASE
        WHEN EXTRACT(HOUR FROM order_time) >= 22
          OR EXTRACT(HOUR FROM order_time) < 6
        THEN 'Night'
        ELSE 'Day'
    END AS time_period,
    COUNT(*) AS total_orders
FROM raw_orders
GROUP BY time_period;