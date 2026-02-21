-- Topic: Constraints

-- Enable Foreign Keys (Required in SQLite)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    price REAL CHECK(price >= 0),
    category TEXT DEFAULT 'General'
);

-- Testing Constraints
-- INSERT INTO products (name, price) VALUES (NULL, 10); -- Fails NOT NULL
-- INSERT INTO products (name, price) VALUES ('A', -5); -- Fails CHECK
