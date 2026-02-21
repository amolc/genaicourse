-- Topic: Data Science with SQLite

-- Date Functions
SELECT DATE('now');
SELECT DATETIME('now');
SELECT STRFTIME('%Y-%m-%d', 'now');

-- Aggregation for Analysis
SELECT
    STRFTIME('%Y-%m', created_at) as month,
    COUNT(*) as user_count
FROM users
GROUP BY month;

-- Handling NULLs
SELECT COALESCE(email, 'No Email') FROM users;
