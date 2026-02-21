-- Topic: Subqueries

-- Single Row Subquery
SELECT * FROM users WHERE age > (SELECT AVG(age) FROM users);

-- Multiple Row Subquery
SELECT * FROM users WHERE id IN (SELECT user_id FROM orders);

-- Correlated Subquery
SELECT * FROM users u WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.user_id = u.id
);

-- CTE (Common Table Expressions)
WITH user_orders AS (
    SELECT user_id, COUNT(*) as order_count
    FROM orders
    GROUP BY user_id
)
SELECT u.name, uo.order_count
FROM users u
JOIN user_orders uo ON u.id = uo.user_id;
