# Chapter 20 - Indexes in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 38–39

---

Use indexes only when a table is read more than it is updated. Indexes make SELECT queries faster
but slow down INSERT , UPDATE , and DELETE operations.
What Is an Index
An index is a data structure that helps MySQL find rows quickly without scanning the entire table.
Think of it like an index page in a book.
Creating an Index
Index on a Frequently Searched Column
CREATE INDEX idx_orders_city
ON orders (city);
This speeds up queries that filter by city.
Using the Index
SELECT *
FROM orders
WHERE city = 'Delhi';
MySQL can use the index to locate rows faster.
Composite Index
An index can be created on multiple columns.
CREATE INDEX idx_orders_city_status
ON orders (city, order_status);
Useful when queries filter by both city and order status.
When NOT to Use Indexes
Columns with very few unique values
Tables with frequent updates
Small tables
Indexes are not free, they trade write performance for read speed.
Removing an Index
DROP INDEX idx_orders_city ON orders;
Deletes the index but keeps the table data.
Key Points
Indexes speed up SELECT
Indexes slow down INSERT , UPDATE , DELETE
Create indexes only on frequently searched columns
