# Chapter 23 - GROUP BY in SQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 44–45

---

GROUP BY is used to group rows that have the same values and perform calculations on each group.
It is commonly used with aggregate functions.
GROUP BY with COUNT
SELECT city, COUNT(*) AS total_orders
FROM orders
GROUP BY city;
Returns the number of orders from each city.
GROUP BY with SUM
SELECT category,
SUM(quantity * price_per_unit) AS total_sales
FROM orders
GROUP BY category;
Calculates total sales for each category.
GROUP BY with AVG
SELECT city, AVG(price_per_unit) AS avg_price
FROM orders
GROUP BY city;
Returns the average price per city.
GROUP BY with Multiple Columns
SELECT city, order_status, COUNT(*) AS count
FROM orders
GROUP BY city, order_status;
Groups data by both city and order status.
GROUP BY Rules
Every selected column must be either
in GROUP BY , or
inside an aggregate function
GROUP BY reduces multiple rows into one row per group
GROUP BY with ORDER BY
SELECT category, COUNT(*) AS total_orders
FROM orders
GROUP BY category
ORDER BY total_orders DESC;
Sorts groups based on aggregated values.
HAVING Clause
HAVING is used to filter groups after aggregation.
SELECT city, COUNT(*) AS total_orders
FROM orders
GROUP BY city
HAVING COUNT(*) > 5;
Returns cities with more than 5 orders.
