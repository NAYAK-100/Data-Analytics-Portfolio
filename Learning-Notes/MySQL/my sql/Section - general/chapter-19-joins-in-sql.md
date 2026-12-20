# Chapter 19 - JOINs in SQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 36–37

---

JOINs are used to combine data from multiple tables based on a related column.
Here, both tables are connected using seller_id .
Tables Involved
orders Contains order details and seller_id
sellers Contains seller information
INNER JOIN
Returns only rows where matching data exists in both tables.
SELECT
o.order_id,
o.product,
o.city AS customer_city,
s.seller_name
FROM orders o
INNER JOIN sellers s
ON o.seller_id = s.seller_id;
Only orders that have a valid seller are shown.
LEFT JOIN
Returns all orders, even if the seller is missing.
SELECT
o.order_id,
o.product,
s.seller_name
FROM orders o
LEFT JOIN sellers s
ON o.seller_id = s.seller_id;
Orders without a seller will show NULL for seller details.
RIGHT JOIN
Returns all sellers, even if they have no orders.
SELECT
s.seller_name,
o.order_id,
o.product
FROM orders o
RIGHT JOIN sellers s
ON o.seller_id = s.seller_id;
Sellers with no orders will show NULL for order columns.
JOIN with WHERE Condition
SELECT
o.order_id,
o.product,
s.seller_name
FROM orders o
JOIN sellers s
ON o.seller_id = s.seller_id
WHERE o.order_status = 'Delivered';
Filters only delivered orders.
Key Points to Remember
INNER JOIN returns matching rows only
LEFT JOIN keeps all left table rows
RIGHT JOIN keeps all right table rows
JOINs use foreign key relationships
