# Chapter 25 - ROLLUP in SQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 48–49

---

ROLLUP is used with GROUP BY to generate summary rows like subtotals and a grand total.
It is mainly used in reporting and analytics.
Basic ROLLUP Example
SELECT city,
category,
SUM(quantity * price_per_unit) AS total_sales
FROM orders
GROUP BY city, category WITH ROLLUP;
This query produces:
Sales per city and category
Subtotal for each city
One grand total row at the end
How to Read ROLLUP Results
(city, category) Normal grouped data
(city, NULL) Total sales for that city
(NULL, NULL) Grand total of all sales
ROLLUP with Single Column
SELECT category,
COUNT(*) AS total_orders
FROM orders
GROUP BY category WITH ROLLUP;
This gives:
Order count per category
Overall total orders
Identifying Total Rows
SELECT
city,
category,
SUM(quantity * price_per_unit) AS total_sales
FROM orders
GROUP BY city, category WITH ROLLUP;
Rows containing NULL values represent summary totals, not missing data.
When to Use ROLLUP
Business reports
Sales summaries
Dashboard totals
Financial aggregation
Key Points
ROLLUP adds subtotals automatically
Order of columns in GROUP BY matters
Supported natively in MySQL
