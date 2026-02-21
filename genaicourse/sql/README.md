# SQLite Quick Guide

## Topic: What is SQLite

Explanation:
- SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine.
- Unlike MySQL or PostgreSQL, SQLite is serverless; the database is a single file on disk.

Code snippets:
```sql
-- Check SQLite version
SELECT sqlite_version();
```

Snippet explanation:
- Queries the built-in function to return the SQLite library version.

---

## Topic: Features of SQLite

Explanation:
- **Serverless**: No separate server process to install or configure.
- **Single File**: The entire database is stored in a single cross-platform disk file.
- **Zero Configuration**: No setup or administration needed.
- **Self-Contained**: Minimal dependencies.
- **ACID Compliant**: Atomicity, Consistency, Isolation, Durability.

---

## Topic: SQLite vs MySQL/PostgreSQL

Explanation:
- **SQLite**: Best for embedded devices, mobile apps, small to medium websites, and testing. Concurrency is limited (file-level locking).
- **MySQL/PostgreSQL**: Client-server model, suitable for high-concurrency, large-scale applications. Supports user management and advanced features.

---

## Topic: Installation & Setup

Explanation:
- Pre-installed on macOS and many Linux distributions.
- On Windows, download the command-line tools from sqlite.org.
- Python has built-in support via the `sqlite3` module.

---

## Topic: SQLite CLI (Command Line Interface)

Explanation:
- The `sqlite3` command-line program allows you to manually enter and execute SQL statements.

Code snippets:
```bash
$ sqlite3 test.db
sqlite> .help
sqlite> .tables
sqlite> .schema users
sqlite> .quit
```

Snippet explanation:
- Opens (or creates) `test.db`.
- `.help`: Lists meta-commands.
- `.tables`: Lists tables in the database.
- `.schema`: Shows the CREATE statement for a table.
- `.quit`: Exits the CLI.

---

## Topic: SQLite Data Types

Explanation:
- SQLite uses dynamic typing. Values have types, not columns (mostly).
- **NULL**: The value is a NULL value.
- **INTEGER**: Signed integer (1, 2, 3, 4, 6, or 8 bytes).
- **REAL**: Floating point value (8-byte IEEE floating point number).
- **TEXT**: String (UTF-8, UTF-16BE or UTF-16LE).
- **BLOB**: Binary Large Object (stored exactly as input).
- **Type Affinity**: Columns can have a preferred type (e.g., INTEGER), but you can still store TEXT in an INTEGER column (with some exceptions like PRIMARY KEY).

---

## Topic: Database & Table Operations

Explanation:
- **CREATE DATABASE**: SQLite creates a database file automatically when you connect to it. No explicit CREATE DATABASE command.
- **ATTACH DATABASE**: Adds another database file to the current connection.
- **DETACH DATABASE**: Removes an attached database.
- **CREATE TABLE**: Defines a new table.
- **DROP TABLE**: Deletes a table.
- **ALTER TABLE**: Modifies a table (Rename, Add Column).
- **RENAME TABLE**: Part of ALTER TABLE.

Code snippets:
```sql
-- Create table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER
);

-- Add column
ALTER TABLE users ADD COLUMN email TEXT;

-- Rename table
ALTER TABLE users RENAME TO customers;

-- Drop table
DROP TABLE IF EXISTS customers;
```

Snippet explanation:
- `IF NOT EXISTS` prevents errors if the table already exists.
- `INTEGER PRIMARY KEY` makes the column an alias for ROWID (auto-incrementing).
- `ALTER TABLE` in SQLite is limited (cannot drop columns in older versions, but newer versions support it).

---

## Topic: CRUD Operations

Explanation:
- **INSERT**: Add rows.
- **SELECT**: Retrieve rows.
- **UPDATE**: Modify rows.
- **DELETE**: Remove rows.

Code snippets:
```sql
-- Insert
INSERT INTO users (name, age) VALUES ('Alice', 30);

-- Select
SELECT * FROM users;

-- Update
UPDATE users SET age = 31 WHERE name = 'Alice';

-- Delete
DELETE FROM users WHERE name = 'Alice';
```

Snippet explanation:
- Basic operations to manage data. Always use `WHERE` with UPDATE/DELETE to avoid affecting all rows.

---

## Topic: Filtering & Conditions

Explanation:
- **WHERE**: Filter rows based on conditions.
- **AND / OR / NOT**: Combine conditions.
- **IN**: Match a value in a list.
- **BETWEEN**: Match a value in a range.
- **LIKE**: Pattern matching (% matches any sequence, _ matches single char).
- **IS NULL**: Check for NULL values.

Code snippets:
```sql
SELECT * FROM users WHERE age > 25 AND name LIKE 'A%';
SELECT * FROM users WHERE age IN (25, 30, 35);
SELECT * FROM users WHERE email IS NULL;
```

Snippet explanation:
- Filters users older than 25 whose name starts with 'A'.
- Finds users with specific ages.
- Finds users with no email set.

---

## Topic: Aggregate Functions

Explanation:
- **COUNT()**: Counts rows.
- **SUM()**: Sums a numeric column.
- **AVG()**: Calculates average.
- **MIN()**: Finds minimum value.
- **MAX()**: Finds maximum value.
- **GROUP BY**: Groups rows sharing a property.
- **HAVING**: Filters groups (like WHERE but for groups).

Code snippets:
```sql
SELECT COUNT(*) FROM users;
SELECT age, COUNT(*) FROM users GROUP BY age HAVING COUNT(*) > 1;
```

Snippet explanation:
- Counts total users.
- Groups users by age and shows ages with more than one user.

---

## Topic: Joins

Explanation:
- **INNER JOIN**: Returns rows with match in both tables.
- **LEFT JOIN**: Returns all rows from left table, and matched rows from right.
- **CROSS JOIN**: Cartesian product (all combinations).
- **Note**: SQLite does not support RIGHT JOIN or FULL OUTER JOIN directly.

Code snippets:
```sql
SELECT u.name, o.order_date
FROM users u
INNER JOIN orders o ON u.id = o.user_id;
```

Snippet explanation:
- Selects user name and order date where user IDs match.

---

## Topic: Constraints

Explanation:
- **PRIMARY KEY**: Unique identifier.
- **FOREIGN KEY**: Enforces relationship (must be enabled manually in SQLite with `PRAGMA foreign_keys = ON;`).
- **UNIQUE**: Ensures all values in column are different.
- **NOT NULL**: Prevents NULL values.
- **CHECK**: Ensures values satisfy a condition.
- **DEFAULT**: Sets a default value if none provided.

Code snippets:
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    price REAL CHECK(price >= 0),
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
```

Snippet explanation:
- Defines strict rules for data integrity.

---

## Topic: Indexes

Explanation:
- **CREATE INDEX**: Creates an index for faster retrieval.
- **UNIQUE INDEX**: Enforces uniqueness and speed.
- **DROP INDEX**: Removes an index.

Code snippets:
```sql
CREATE INDEX idx_user_name ON users(name);
DROP INDEX idx_user_name;
```

Snippet explanation:
- Indexes improve SELECT performance but slow down INSERT/UPDATE/DELETE.

---

## Topic: Views

Explanation:
- Virtual tables based on the result-set of an SQL statement.
- **CREATE VIEW**: Define a view.
- **DROP VIEW**: Remove a view.

Code snippets:
```sql
CREATE VIEW high_value_users AS
SELECT * FROM users WHERE spent > 1000;
```

Snippet explanation:
- Simplifies complex queries by saving them as a view.

---

## Topic: Transactions

Explanation:
- **BEGIN TRANSACTION**: Start a transaction.
- **COMMIT**: Save changes.
- **ROLLBACK**: Undo changes.
- Ensures data consistency (ACID).

Code snippets:
```sql
BEGIN TRANSACTION;
UPDATE account SET balance = balance - 100 WHERE id = 1;
UPDATE account SET balance = balance + 100 WHERE id = 2;
COMMIT;
```

Snippet explanation:
- Either both updates happen, or neither (if an error occurs and you rollback).

---

## Topic: Advanced Topics

Explanation:
- **Subqueries**: Queries nested inside other queries.
- **CASE Statement**: Conditional logic in queries.
- **UNION / UNION ALL**: Combine result sets.
- **EXISTS**: Check if subquery returns any rows.
- **Triggers**: Auto-execute code on events.
- **Date & Time**: SQLite stores dates as TEXT, REAL, or INTEGER.
- **Window Functions**: Perform calculations across a set of table rows related to the current row (e.g., RANK, LEAD).

Code snippets:
```sql
SELECT name,
       CASE WHEN age >= 18 THEN 'Adult' ELSE 'Minor' END AS status
FROM users;
```

Snippet explanation:
- Returns 'Adult' or 'Minor' based on age.

---

## Topic: SQLite with Python

Explanation:
- Use the `sqlite3` module.
- Connect, Create Cursor, Execute, Commit, Close.

Code snippets:
```python
import sqlite3
conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM users')
rows = cursor.fetchall()
conn.close()
```

Snippet explanation:
- Standard pattern for interacting with SQLite in Python.
