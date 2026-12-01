SELECT
    LEFT(product_name, 35) AS product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 10; 

SELECT
    LEFT(product_name, 35) AS product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 10; 

SELECT
    LEFT(product_name, 35) AS product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY product_name
HAVING SUM(profit) < 0
ORDER BY SUM(profit) ASC
LIMIT 10; 

SELECT
    DATE_FORMAT(
        STR_TO_DATE(order_date, '%m/%d/%Y'),
        '%Y-%m'
    ) AS sales_month,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY sales_month
ORDER BY sales_month;

SELECT
    region,
    category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY region, category
ORDER BY region, total_profit DESC; 

SELECT
    category,
    discount,
    COUNT(*) AS total_records,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY category, discount
ORDER BY category, discount; 

SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(discount), 2) AS average_discount
FROM sales_intelligence.superstore_sales
GROUP BY category, sub_category
ORDER BY total_profit ASC; 

SELECT
    segment,
    COUNT(DISTINCT customer_id) AS total_customers,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY segment
ORDER BY total_sales DESC; 

SELECT
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY customer_id, customer_name
ORDER BY total_sales DESC
LIMIT 10; 

SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(sales), 2) AS average_sales
FROM sales_intelligence.superstore_sales
GROUP BY ship_mode
ORDER BY total_sales DESC;

SELECT
    state,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales_intelligence.superstore_sales
GROUP BY state
ORDER BY total_sales DESC
LIMIT 10; 

SELECT
    CASE
        WHEN order_count = 1 THEN 'One-time Customer'
        WHEN order_count BETWEEN 2 AND 5 THEN '2-5 Orders'
        WHEN order_count BETWEEN 6 AND 10 THEN '6-10 Orders'
        ELSE 'More than 10 Orders'
    END AS customer_group,
    COUNT(*) AS total_customers
FROM (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS order_count
    FROM sales_intelligence.superstore_sales
    GROUP BY customer_id
) AS customer_orders
GROUP BY customer_group
ORDER BY total_customers DESC;