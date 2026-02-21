-- Topic: Window Functions

-- ROW_NUMBER()
SELECT
    user_id,
    amount,
    ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY amount DESC) as rn
FROM orders;

-- RANK()
SELECT
    user_id,
    amount,
    RANK() OVER (ORDER BY amount DESC) as rank_val
FROM orders;

-- LEAD() / LAG()
SELECT
    order_id,
    amount,
    LAG(amount) OVER (ORDER BY order_id) as prev_amount,
    LEAD(amount) OVER (ORDER BY order_id) as next_amount
FROM orders;
