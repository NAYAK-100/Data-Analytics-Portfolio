# Chapter 26 - Stored Procedures in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 50–51

---

A stored procedure is a saved block of SQL statements that runs as a single unit. It helps reuse logic,
reduce repetition, and keep business logic inside the database.
Why We Change the Delimiter
By default, MySQL uses ; to end a statement.
A stored procedure contains multiple SQL statements, each ending with ; . So MySQL gets confused
about where the procedure ends.
To fix this, we temporarily change the delimiter.
Changing the Delimiter
DELIMITER //
Now MySQL will treat // as the end of the procedure.
Creating a Stored Procedure
Example: Get Delivered Orders
CREATE PROCEDURE get_delivered_orders()
BEGIN
SELECT *
FROM orders
WHERE order_status = 'Delivered';
END //
The procedure ends with // , not ; .
Resetting the Delimiter
DELIMITER ;
Always reset the delimiter after creating the procedure.
Calling a Stored Procedure
CALL get_delivered_orders();
This executes the stored procedure.
Stored Procedure with Parameter
DELIMITER //
CREATE PROCEDURE get_orders_by_city(IN city_name VARCHAR(50))
BEGIN
SELECT *
FROM orders
WHERE city = city_name;
END //
DELIMITER ;
Calling the Procedure with Parameter
CALL get_orders_by_city('Delhi');
Why Use Stored Procedures
Reuse SQL logic
Improve maintainability
Reduce network traffic
Centralize business rules
Key Points
Stored procedures are reusable SQL blocks
Delimiter is changed to avoid confusion
Always reset the delimiter after use
