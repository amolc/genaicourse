-- Topic: Setup and DDL
-- SQLite creates a database file directly.
-- To create a database, simply run: sqlite3 database.db

-- Topic: Data Types
-- NULL, INTEGER, REAL, TEXT, BLOB

-- Topic: Create Table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Topic: Alter Table
ALTER TABLE users ADD COLUMN age INTEGER;

-- Topic: Rename Table
ALTER TABLE users RENAME TO customers;

-- Topic: Drop Table
DROP TABLE IF EXISTS customers;

-- Re-create users table for following examples
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    age INTEGER
);
