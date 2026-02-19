CREATE SCHEMA IF NOT EXISTS dwh;
CREATE SCHEMA IF NOT EXISTS dwh_test;

CREATE TABLE IF NOT EXISTS dwh.dim_customers (
    customer_id INT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    country TEXT
);

CREATE TABLE IF NOT EXISTS dwh.dim_products (
    product_id INT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price NUMERIC(12, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS dwh.fact_orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    total_amount NUMERIC(14, 2) NOT NULL,
    total_items INT NOT NULL
);

CREATE TABLE IF NOT EXISTS dwh_test.dim_customers (
    customer_id INT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    country TEXT
);

CREATE TABLE IF NOT EXISTS dwh_test.dim_products (
    product_id INT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price NUMERIC(12, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS dwh_test.fact_orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    total_amount NUMERIC(14, 2) NOT NULL,
    total_items INT NOT NULL
);

