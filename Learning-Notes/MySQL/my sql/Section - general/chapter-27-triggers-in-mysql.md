# Chapter 27 - Triggers in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 52–54

---

A trigger is a piece of SQL that automatically runs when a specific event happens on a table.
Triggers are commonly used for:
Logging changes
Enforcing rules
Maintaining audit history
Practical Scenario
Whenever an order is cancelled, we want to store a record of that cancellation.
This should happen automatically, without writing extra queries.
Step 1: Create a Log Table
CREATE TABLE order_cancellations (
log_id INT PRIMARY KEY AUTO_INCREMENT,
order_id INT,
cancelled_on DATETIME,
reason VARCHAR(100)
);
This table stores cancellation history.
Step 2: Change the Delimiter
DELIMITER //
We change the delimiter because a trigger contains multiple SQL statements.
Step 3: Create the Trigger
CREATE TRIGGER trg_log_order_cancel
AFTER UPDATE ON orders
FOR EACH ROW
BEGIN
IF NEW.order_status = 'Cancelled'
AND OLD.order_status <> 'Cancelled' THEN
INSERT INTO order_cancellations
(order_id, cancelled_on, reason)
VALUES
(NEW.order_id, NOW(), 'Order cancelled by user');
END IF;
END //
Step 4: Reset the Delimiter
DELIMITER ;
How the Trigger Works
Runs after an update on orders
Checks if the order status changed to Cancelled
Automatically inserts a log record
Testing the Trigger
UPDATE orders
SET order_status = 'Cancelled'
WHERE order_id = 2;
Now check the log table:
SELECT * FROM order_cancellations;
A cancellation record is automatically created.
Other Commonly Used Triggers
BEFORE INSERT
AFTER INSERT
BEFORE UPDATE
BEFORE DELETE
AFTER DELETE
Why Triggers Are Powerful
No manual logging needed
Logic runs automatically
Prevents missed business rules
Keeps database consistent
Important Notes
Triggers run automatically
Cannot be called manually
Use carefully, they add hidden logic
