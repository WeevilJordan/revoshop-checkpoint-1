-- 1. Top 3 most expensive in-stock products (combines WHERE, ORDER BY, and LIMIT)
SELECT id, product_name, price, stock
FROM products
WHERE stock > 0
ORDER BY price DESC
LIMIT 3;

-- 2. Recent delivered or shipped orders sorted newest first
SELECT id, user_id, status, total_price, ordered_at
FROM orders
WHERE status IN ('delivered', 'shipped')
ORDER BY ordered_at DESC
LIMIT 5;

-- 3. Line items joined across users, orders, order_items, and products
SELECT
    u.name AS customer_name,
    o.id AS order_id,
    o.status,
    p.product_name,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS line_total
FROM order_items oi
JOIN orders o ON oi.order_id = o.id
JOIN users u ON o.user_id = u.id
JOIN products p ON oi.product_id = p.id
WHERE o.status <> 'cancelled'
ORDER BY o.ordered_at DESC, u.name ASC
LIMIT 10;
