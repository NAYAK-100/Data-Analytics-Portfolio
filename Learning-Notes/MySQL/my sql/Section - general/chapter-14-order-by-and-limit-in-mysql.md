# Chapter 14 - ORDER BY and LIMIT in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 22–23

---

ORDER BY is used to sort data, and LIMIT is used to control how many rows are returned.
Sorting Data Using ORDER BY
Sort by Price (Low to High)
SELECT *
FROM orders
ORDER BY price_per_unit;
Sorts orders in ascending order by default.
Sort by Price (High to Low)
SELECT *
FROM orders
ORDER BY price_per_unit DESC;
Sorts orders from highest to lowest price.
Sort by Date
SELECT order_id, customer_name, order_date
FROM orders
ORDER BY order_date DESC;
Shows the latest orders first.
Sorting by Multiple Columns
SELECT *
FROM orders
ORDER BY city ASC, price_per_unit DESC;
First sorts by city, then by price within each city.
Limiting the Number of Rows
SELECT *
FROM orders
LIMIT 5;
Returns only the first 5 rows.
Using ORDER BY with LIMIT
SELECT customer_name, product, price_per_unit
FROM orders
ORDER BY price_per_unit DESC
LIMIT 3;
Returns the top 3 most expensive orders.
OFFSET with LIMIT
SELECT *
FROM orders
ORDER BY order_date
LIMIT 5 OFFSET 5;
Skips the first 5 rows and returns the next 5.
Key Points
ORDER BY controls sorting
LIMIT controls how many rows are shown
Always use ORDER BY with LIMIT for predictable results
