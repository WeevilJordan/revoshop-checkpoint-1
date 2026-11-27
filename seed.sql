-- 1. Users
INSERT INTO users (name, email, city, created_at) VALUES
    ('Alice Johnson', 'alice@example.com', 'New York', '2025-01-15 09:30:00'),
    ('Bob Smith', 'bob@example.com', 'Chicago', '2025-02-03 14:10:00'),
    ('Carla Gomez', 'carla@example.com', 'Austin', '2025-02-20 11:45:00'),
    ('David Lee', 'david@example.com', 'Seattle', '2025-03-08 16:00:00'),
    ('Emma Wilson', 'emma@example.com', 'Boston', '2025-03-22 10:15:00');

-- 2. Categories
INSERT INTO categories (name, description) VALUES
    ('Electronics', 'Peripherals, audio gear, monitors, and accessories'),
    ('Stationery', 'Notebooks, pens, and desk supplies'),
    ('Home Office', 'Ergonomic seating, lamps, and workspace essentials'),
    ('Lifestyle', 'Everyday bottles, bags, and drinkware');

-- 3. Products
INSERT INTO products (category_id, product_name, price, stock)
SELECT c.id, v.product_name, v.price, v.stock
FROM (
    VALUES
        ('Electronics', 'Wireless Mouse', 24.99, 150),
        ('Electronics', 'Mechanical Keyboard', 89.50, 75),
        ('Electronics', '27" Monitor', 229.99, 30),
        ('Stationery', 'Notebook (A5)', 4.75, 500),
        ('Stationery', 'Gel Pen Pack (10)', 7.20, 400),
        ('Home Office', 'Desk Lamp', 32.40, 90),
        ('Home Office', 'Ergonomic Chair', 189.00, 25),
        ('Lifestyle', 'Water Bottle', 14.95, 200)
) AS v(category_name, product_name, price, stock)
JOIN categories c ON c.name = v.category_name;

-- 4. Orders
INSERT INTO orders (user_id, ordered_at, status, total_price)
SELECT u.id, v.ordered_at::TIMESTAMP, v.status, v.total_price
FROM (
    VALUES
        ('alice@example.com', '2025-06-10 10:00:00', 'delivered', 114.49),
        ('bob@example.com', '2025-06-12 15:20:00', 'shipped', 229.99),
        ('carla@example.com', '2025-06-20 12:05:00', 'delivered', 19.15),
        ('david@example.com', '2025-06-25 18:40:00', 'pending', 221.40),
        ('emma@example.com', '2025-07-01 09:15:00', 'cancelled', 14.95)
) AS v(email, ordered_at, status, total_price)
JOIN users u ON u.email = v.email;

-- 5. Order Items (Junction table linking orders and products)
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT o.id, p.id, v.quantity, p.price
FROM (
    VALUES
        ('alice@example.com', '2025-06-10 10:00:00', 'Wireless Mouse', 1),
        ('alice@example.com', '2025-06-10 10:00:00', 'Mechanical Keyboard', 1),
        ('bob@example.com', '2025-06-12 15:20:00', '27" Monitor', 1),
        ('carla@example.com', '2025-06-20 12:05:00', 'Notebook (A5)', 1),
        ('carla@example.com', '2025-06-20 12:05:00', 'Gel Pen Pack (10)', 2),
        ('david@example.com', '2025-06-25 18:40:00', 'Desk Lamp', 1),
        ('david@example.com', '2025-06-25 18:40:00', 'Ergonomic Chair', 1),
        ('emma@example.com', '2025-07-01 09:15:00', 'Water Bottle', 1)
) AS v(email, ordered_at, product_name, quantity)
JOIN users u ON u.email = v.email
JOIN orders o ON o.user_id = u.id AND o.ordered_at = v.ordered_at::TIMESTAMP
JOIN products p ON p.product_name = v.product_name;
