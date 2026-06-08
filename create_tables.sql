-- Sales Analytics Data Pipeline
-- Table creation script

DROP TABLE IF EXISTS sales_orders;

CREATE TABLE sales_orders (
    row_id INTEGER,
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(150),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    region VARCHAR(50),
    product_id VARCHAR(100),
    category VARCHAR(100),
    sub_category VARCHAR(100),
    product_name VARCHAR(255),
    sales DECIMAL(12, 2),
    shipping_days INTEGER,
    order_year INTEGER,
    order_month INTEGER,
    order_month_year VARCHAR(20),
    order_quarter VARCHAR(10),
    order_weekday VARCHAR(20),
    sales_band VARCHAR(20)
);
