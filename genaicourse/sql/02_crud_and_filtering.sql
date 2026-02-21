-- Topic: CRUD Operations

-- INSERT
INSERT INTO users (name, email, age) VALUES ('Alice', 'alice@example.com', 30);
INSERT INTO users (name, email, age) VALUES ('Bob', 'bob@example.com', 25);
INSERT INTO users (name, email, age) VALUES ('Charlie', 'charlie@example.com', 35);

-- SELECT
SELECT * FROM users;
SELECT name, age FROM users;

-- UPDATE
UPDATE users SET age = 31 WHERE name = 'Alice';

-- DELETE
DELETE FROM users WHERE name = 'Charlie';

-- Topic: Filtering & Conditions

-- WHERE
SELECT * FROM users WHERE age > 25;

-- AND / OR / NOT
SELECT * FROM users WHERE age > 25 AND name LIKE 'A%';

-- IN
SELECT * FROM users WHERE age IN (25, 30, 31);

-- BETWEEN
SELECT * FROM users WHERE age BETWEEN 20 AND 30;

-- LIKE
SELECT * FROM users WHERE email LIKE '%@example.com';

-- IS NULL
SELECT * FROM users WHERE email IS NULL;
