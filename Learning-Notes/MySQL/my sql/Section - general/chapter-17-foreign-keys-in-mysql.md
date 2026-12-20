# Chapter 17 - Foreign Keys in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 30–32

---

A FOREIGN KEY connects two tables and ensures that the relationship between them is valid. It
prevents orders from referencing sellers that do not exist.
Existing Table: orders
The orders table already exists and stores order details.
Now we want each order to be associated with a seller.
Step 1: Create sellers Table
CREATE TABLE sellers (
seller_id INT PRIMARY KEY AUTO_INCREMENT,
seller_name VARCHAR(100) UNIQUE NOT NULL,
city VARCHAR(50)
);
This table stores unique seller information.
Step 2: Add Seller Column to orders
ALTER TABLE orders
ADD COLUMN seller_id INT;
This column will store the seller for each order.
Step 3: Create Foreign Key Relationship
ALTER TABLE orders
ADD CONSTRAINT fk_orders_seller
FOREIGN KEY (seller_id)
REFERENCES sellers(seller_id);
This ensures:
Every seller_id in orders must exist in sellers
Invalid seller references are not allowed
You can also create the foreign key while creating the orders table:
CREATE TABLE orders (
order_id INT PRIMARY KEY AUTO_INCREMENT,
customer_name VARCHAR(100),
city VARCHAR(50),
product VARCHAR(100),
category VARCHAR(50),
quantity INT,
price_per_unit DECIMAL(10,2),
discount_percent INT,
order_date DATE,
delivery_date DATE,
payment_mode VARCHAR(30),
order_status VARCHAR(30),
rating INT,
seller_id INT,
CONSTRAINT fk_orders_seller
FOREIGN KEY (seller_id)
REFERENCES sellers(seller_id)
);
Example: Valid Data Insert
INSERT INTO sellers (seller_name, city)
VALUES ('TechWorld', 'Delhi');
INSERT INTO orders (seller_id, product, quantity, price_per_unit)
VALUES (1, 'Laptop', 1, 65000);
This works because seller 1 exists.
Example: Invalid Insert (Will Fail)
INSERT INTO orders (seller_id, product, quantity, price_per_unit)
VALUES (999, 'Laptop', 1, 65000);
This fails because seller 999 does not exist.
Failed Data Deletion Due to Foreign Key
DELETE FROM sellers
WHERE seller_id = 1;
This fails if there are orders linked to seller 1 .
Why Foreign Keys Matter
Enforces data integrity
Prevents invalid relationships
Makes data consistent
Essential for relational databases
