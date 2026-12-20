# Chapter 21 - Views in SQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 40–41

---

A view is a saved SQL query that behaves like a virtual table. It does not store data, it only stores the
query.
Views are used to simplify queries, hide complexity, and control data access.
Creating a View
CREATE VIEW delivered_orders AS
SELECT order_id,
customer_name,
city,
product,
price_per_unit,
order_date
FROM orders
WHERE order_status = 'Delivered';
This view shows only delivered orders.
Using a View
SELECT *
FROM delivered_orders;
You can query a view just like a table.
Why Use Views
Reuse complex queries
Improve readability
Restrict access to sensitive columns
Keep business logic in one place
Updating Data Through a View
UPDATE delivered_orders
SET price_per_unit = price_per_unit + 500
WHERE order_id = 1;
If the view is simple, updates affect the original table.
Dropping a View
DROP VIEW delivered_orders;
Deletes the view, not the table.
Key Difference
View: Virtual, stores query only
Table: Physical, stores actual data
