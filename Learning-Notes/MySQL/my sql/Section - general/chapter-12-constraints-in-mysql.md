# Chapter 12 - Constraints in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 18–19

---

Constraints are rules applied to table columns to control what data can be stored. They help maintain
data accuracy and integrity.
Commonly Used Constraints
UNIQUE
Ensures that all values in a column are different. No duplicate values are allowed.
NOT NULL
Ensures that a column cannot store NULL values.
CHECK
Applies a condition that every value in the column must satisfy.
DEFAULT
Automatically assigns a value if no value is provided.
Creating Table with Constraints
Step 1: Create employees Table
CREATE TABLE employees (
emp_id INT PRIMARY KEY AUTO_INCREMENT,
email VARCHAR(150) UNIQUE,
name VARCHAR(100) NOT NULL,
age INT CHECK (age >= 18),
department VARCHAR(50) DEFAULT 'General',
salary DECIMAL(10,2) CHECK (salary > 0),
joining_date DATE DEFAULT (CURRENT_DATE)
);
This table demonstrates multiple constraints together.
UNIQUE Constraint Example
INSERT INTO employees (email, name, age, salary)
VALUES ('amit@company.com', 'Amit Sharma', 25, 45000);
Trying to insert the same email again will fail.
NOT NULL Constraint Example
INSERT INTO employees (email, age, salary)
VALUES ('neha@company.com', 24, 40000);
This will fail because name cannot be NULL.
CHECK Constraint Example
INSERT INTO employees (email, name, age, salary)
VALUES ('rahul@company.com', 'Rahul Khan', 16, 30000);
This will fail because age must be 18 or above.
DEFAULT Constraint Example
INSERT INTO employees (email, name, age, salary)
VALUES ('pooja@company.com', 'Pooja Nair', 26, 50000);
department will be set to General
joining_date will be set to today’s date
Viewing the Data
SELECT * FROM employees;
