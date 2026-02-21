-- Topic: Aggregate Functions

-- COUNT()
SELECT COUNT(*) AS total_users FROM users;

-- SUM()
SELECT SUM(age) AS total_age FROM users;

-- AVG()
SELECT AVG(age) AS avg_age FROM users;

-- MIN()
SELECT MIN(age) AS min_age FROM users;

-- MAX()
SELECT MAX(age) AS max_age FROM users;

-- GROUP BY
SELECT age, COUNT(*) AS count
FROM users
GROUP BY age;

-- HAVING
SELECT age, COUNT(*) AS count
FROM users
GROUP BY age
HAVING COUNT(*) > 1;
