# Chapter 15 - Functions in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 24–26

---

Functions are built-in operations that perform calculations or transformations on data. They are
commonly used inside SELECT queries.
Aggregate Functions
These work on multiple rows and return a single value.
COUNT
SELECT COUNT(*)
FROM orders;
Returns the total number of orders.
SUM
SELECT SUM(quantity * price_per_unit) AS total_revenue
FROM orders;
Calculates total revenue.
AVG
SELECT AVG(price_per_unit)
FROM orders;
Returns the average product price.
MIN and MAX
SELECT MIN(price_per_unit), MAX(price_per_unit)
FROM orders;
Finds the cheapest and most expensive products.
Scalar Functions
These work on each row individually.
ROUND
SELECT customer_name, ROUND(price_per_unit, 0)
FROM orders;
Rounds the price to the nearest whole number.
UPPER and LOWER
SELECT UPPER(customer_name), LOWER(city)
FROM orders;
Converts text to uppercase or lowercase.
LENGTH
SELECT customer_name, LENGTH(customer_name)
FROM orders;
Returns the number of characters in a string.
Date Functions
CURRENT_DATE
SELECT CURRENT_DATE;
Returns today’s date.
DATEDIFF
SELECT order_id, DATEDIFF(delivery_date, order_date) AS delivery_days
FROM orders;
Calculates delivery time in days.
Using Functions with WHERE
SELECT *
FROM orders
WHERE YEAR(order_date) = 2025;
Filters orders placed in 2025.
Key Points
Aggregate functions summarize data
Scalar functions modify individual values
Functions are often combined with WHERE , ORDER BY , and GROUP BY
