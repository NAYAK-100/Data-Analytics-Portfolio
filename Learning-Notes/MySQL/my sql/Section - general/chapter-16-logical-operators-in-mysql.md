# Chapter 16 - Logical Operators in MySQL

**Source PDF:** my sql.pdf

**Section:** General

**PDF pages:** 27–29

---

Logical operators help us filter data based on conditions.
Using IN
IN is used to match a value against a list of values.
SELECT *
FROM orders
WHERE city IN ('Delhi', 'Mumbai', 'Bangalore');
This returns orders from only the listed cities.
NOT IN
SELECT *
FROM orders
WHERE payment_mode NOT IN ('Cash', 'UPI');
Returns orders where payment was not done using Cash or UPI.
Using BETWEEN and NOT BETWEEN
BETWEEN checks for values within a range and includes both ends.
SELECT *
FROM orders
WHERE price_per_unit BETWEEN 1000 AND 10000;
Returns orders with price between 1000 and 10000.
NOT BETWEEN
SELECT *
FROM orders
WHERE price_per_unit NOT BETWEEN 1000 AND 10000;
Returns orders outside the given price range.
Using LIKE with Wildcards
LIKE is used for pattern matching in text.
% Wildcard
Matches any number of characters.
SELECT *
FROM orders
WHERE customer_name LIKE 'A%';
Returns customers whose name starts with A.
SELECT *
FROM orders
WHERE product LIKE '%Table%';
Returns products containing the word "Table".
_ Wildcard
Matches exactly one character.
SELECT *
FROM orders
WHERE city LIKE 'D_lhi';
Matches Delhi but not Dehli or Dilli .
Combining Logical Conditions
SELECT *
FROM orders
WHERE category IN ('Electronics', 'Furniture')
AND price_per_unit NOT BETWEEN 5000 AND 20000;
Filters data using multiple logical rules.
Key Points
IN replaces multiple OR conditions
NOT BETWEEN filters values outside a range
% matches many characters
_ matches exactly one character
