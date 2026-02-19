CREATE SCHEMA IF NOT EXISTS src;

CREATE TABLE IF NOT EXISTS src.customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name TEXT NOT NULL,
    country TEXT
);

CREATE TABLE IF NOT EXISTS src.products (
    product_id SERIAL PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price NUMERIC(12, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS src.orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES src.customers(customer_id),
    order_date DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS src.order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL REFERENCES src.orders(order_id),
    product_id INT NOT NULL REFERENCES src.products(product_id),
    quantity INT NOT NULL
);

CREATE TABLE IF NOT EXISTS src.payments (
    payment_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL REFERENCES src.orders(order_id),
    amount NUMERIC(14, 2) NOT NULL,
    paid_at DATE NOT NULL
);

INSERT INTO src.customers (customer_name, country) VALUES
('Alice', 'USA'),
('Bob', 'UK'),
('Carlos', 'BR');

INSERT INTO src.products (product_name, category, price) VALUES
('Laptop', 'Electronics', 1000.00),
('Phone', 'Electronics', 500.00),
('Book', 'Books', 20.00);

INSERT INTO src.orders (customer_id, order_date) VALUES
(1, '2024-01-01'),
(1, '2024-01-02'),
(2, '2024-01-03');

INSERT INTO src.order_items (order_id, product_id, quantity) VALUES
(1, 1, 1),
(1, 3, 2),
(2, 2, 1),
(3, 3, 5);

INSERT INTO src.payments (order_id, amount, paid_at) VALUES
(1, 1040.00, '2024-01-01'),
(2, 500.00, '2024-01-02'),
(3, 120.00, '2024-01-03');

