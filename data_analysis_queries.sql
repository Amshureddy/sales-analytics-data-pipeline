-- Sales Analytics Data Pipeline
-- Analysis queries used to validate the cleaned dataset and support dashboard insights

-- 1. Overall KPI summary
SELECT
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    COUNT(DISTINCT product_id) AS total_products
FROM sales_orders;

-- 2. Monthly sales trend
SELECT
    order_month_year,
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_orders
GROUP BY order_month_year
ORDER BY order_month_year;

-- 3. Sales by region
SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_orders
GROUP BY region
ORDER BY total_sales DESC;

-- 4. Sales by category
SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_orders
GROUP BY category
ORDER BY total_sales DESC;

-- 5. Sales by customer segment
SELECT
    segment,
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_orders
GROUP BY segment
ORDER BY total_sales DESC;

-- 6. Sales by ship mode
SELECT
    ship_mode,
    ROUND(SUM(sales), 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_orders
GROUP BY ship_mode
ORDER BY total_sales DESC;

-- 7. Average shipping days by ship mode
SELECT
    ship_mode,
    ROUND(AVG(shipping_days), 2) AS avg_shipping_days
FROM sales_orders
GROUP BY ship_mode
ORDER BY avg_shipping_days;
