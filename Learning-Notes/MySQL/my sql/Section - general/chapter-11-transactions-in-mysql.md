# Chapter 11 - Transactions in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 16–17

---

A transaction is a group of SQL statements that are executed as one unit. Either all changes are saved,
or none of them are.
Turning Auto Commit OFF
By default, MySQL saves every change immediately (auto commit ON). Let's turn it OFF using:
SET autocommit = 0;
This tells MySQL not to save changes automatically.
From now on, changes will be saved only when we explicitly commit them.
What Is Auto Commit
When autocommit is ON (default):
Every INSERT , UPDATE , or DELETE is saved immediately
You cannot undo changes
When autocommit is OFF:
Changes are temporary
You can choose to save or undo them
Example Transaction on orders
Step 1: Update Data
UPDATE orders
SET order_status = 'Cancelled'
WHERE order_id = 3;
The change is not permanent yet.
Step 2: Check the Change
SELECT order_id, order_status
FROM orders
WHERE order_id = 3;
You will see the updated value.
Committing a Transaction
COMMIT;
Saves all changes permanently
Changes cannot be undone after this
Rolling Back a Transaction
ROLLBACK;
Cancels all changes made after the last commit
Restores the data to its previous state
Transaction Flow Summary
SET autocommit = 0
UPDATE / INSERT / DELETE
COMMIT   → save changes
ROLLBACK → undo changes
Important Notes
Transactions work only with transactional engines like InnoDB
SELECT statements do not need commit or rollback
Always use transactions when working with critical data
