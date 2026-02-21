-- Topic: Indexes
CREATE INDEX idx_user_email ON users(email);
-- DROP INDEX idx_user_email;

-- Topic: Views
CREATE VIEW IF NOT EXISTS high_value_orders AS
SELECT * FROM orders WHERE amount > 150;

SELECT * FROM high_value_orders;
-- DROP VIEW high_value_orders;

-- Topic: Transactions
BEGIN TRANSACTION;
UPDATE orders SET amount = amount + 10 WHERE order_id = 1;
-- Simulate error or check condition
COMMIT;

-- Rollback example
BEGIN TRANSACTION;
DELETE FROM orders WHERE order_id = 1;
ROLLBACK;
