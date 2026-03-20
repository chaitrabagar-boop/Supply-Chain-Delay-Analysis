-- 1. View Dataset
SELECT * 
FROM supply_chain_delay
LIMIT 10;

-- 2. Total Orders
SELECT COUNT(*) AS total_orders
FROM supply_chain_delay;

-- 3. Orders Per Market
SELECT 
    market_id,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY market_id
ORDER BY total_orders DESC;

-- 4. Orders by Store Category
SELECT 
    store_primary_category,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY store_primary_category
ORDER BY total_orders DESC;

-- 5. Average Order Value
SELECT 
    AVG(subtotal) AS average_order_value
FROM supply_chain_delay;

-- 6. Peak Order Hours
SELECT 
    HOUR(created_at) AS order_hour,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY order_hour
ORDER BY total_orders DESC;

-- 7. Orders by Day of Week
SELECT 
    DAYNAME(created_at) AS day_name,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY day_name;

-- 8. Average Items Per Order
SELECT 
    AVG(total_items) AS avg_items_per_order
FROM supply_chain_delay;

-- 9. Store Load Analysis
SELECT 
    store_primary_category,
    AVG(total_outstanding_orders) AS avg_outstanding_orders
FROM supply_chain_delay
GROUP BY store_primary_category
ORDER BY avg_outstanding_orders DESC;

-- 10. Partner Workload
SELECT 
    AVG(total_onshift_partners) AS avg_onshift_partners,
    AVG(total_busy_partners) AS avg_busy_partners
FROM supply_chain_delay;

-- 11. Busy Partner Impact
SELECT 
    total_busy_partners,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY total_busy_partners
ORDER BY total_busy_partners;

-- 12. Order Protocol Distribution
SELECT 
    order_protocol,
    COUNT(*) AS total_orders
FROM supply_chain_delay
GROUP BY order_protocol;

-- 13. Most Expensive Orders
SELECT 
    store_id,
    MAX(subtotal) AS highest_order_value
FROM supply_chain_delay
GROUP BY store_id
ORDER BY highest_order_value DESC
LIMIT 10;


