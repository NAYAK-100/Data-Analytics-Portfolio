# Chapter 7 - Inserting Rows in a Table

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 7–8

---

Once a table is created, we can add data to it using the INSERT statement. Each row represents one
record in the table.
Example Table: customers
Assume this table already exists.
CREATE TABLE customers (
customer_id INT PRIMARY KEY AUTO_INCREMENT,
name VARCHAR(100),
email VARCHAR(150),
age INT,
phone VARCHAR(15),
is_active BOOLEAN,
signup_date DATE,
created_at DATETIME,
total_spent DECIMAL(10,2)
);
Inserting a Single Row
INSERT INTO customers
(name, email, age, phone,
is_active, signup_date, created_at, total_spent)
VALUES
('Amit Sharma', 'amit@gmail.com', 28, '9876543210',
TRUE, '2025-01-10',
'2025-01-10 10:30:00', 12000.50);
This adds one customer record to the table.
Inserting Multiple Rows
INSERT INTO customers
(name, email, age, phone,
is_active, signup_date, created_at, total_spent)
VALUES
('Neha Verma', 'neha@gmail.com', 25, '9123456789',
TRUE, '2025-01-12',
'2025-01-12 09:15:00', 5400.00),
('Rahul Khan', 'rahul@gmail.com', 32, '9988776655',
FALSE, '2025-01-15',
'2025-01-15 14:20:00', 0.00);
This inserts multiple rows in a single query.
Viewing Inserted Data
SELECT * FROM customers;
This shows all rows stored in the table.
