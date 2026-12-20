# Chapter 24 - UNION in SQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 46–47

---

UNION is used to combine results of multiple SELECT queries into a single result set.
Rules to remember:
Same number of columns
Same order of columns
Compatible data types
Existing Table: orders
We already have customer orders in the orders table.
Now we will create another table that stores orders placed by employees.
Creating employee_orders Table
CREATE TABLE employee_orders (
order_id INT,
name VARCHAR(100),
city VARCHAR(50),
product VARCHAR(100),
price_per_unit DECIMAL(10,2)
);
This table has a similar structure so it can be combined with orders .
Inserting Data into employee_orders
INSERT INTO employee_orders
VALUES
(201, 'Ravi Kumar', 'Delhi', 'Laptop', 62000),
(202, 'Sneha Patel', 'Mumbai', 'Headphones', 2300),
(203, 'Ankit Verma', 'Pune', 'Office Chair', 11000),
(204, 'Ananya Roy', 'Kolkata', 'Study Table', 15000);
Using UNION
SELECT order_id, customer_name AS name, city, product, price_per_unit
FROM orders
UNION
SELECT order_id, name, city, product, price_per_unit
FROM employee_orders;
This combines:
Customer orders
Employee orders into one result set.
Duplicate rows are removed automatically.
Using UNION ALL
SELECT order_id, customer_name AS name, city, product, price_per_unit
FROM orders
UNION ALL
SELECT order_id, name, city, product, price_per_unit
FROM employee_orders;
This keeps all rows, including duplicates.
Key Difference
UNION Removes duplicates
UNION ALL Keeps duplicates and is faster
When to Use UNION
Combining similar data from multiple tables
Creating combined reports
Merging historical or temporary data
