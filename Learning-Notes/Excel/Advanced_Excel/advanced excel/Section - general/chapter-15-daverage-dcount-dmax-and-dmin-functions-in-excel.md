# Chapter 15 - DAVERAGE, DCOUNT, DMAX and DMIN Functions in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 38–40

---

These are List Functions in Excel. They work on structured tables and calculate results based on
criteria.
All of them follow the same structure:
=DFUNCTION(database, field, criteria)
Where DFUNCTION can be:
DAVERAGE
DCOUNT
DMAX
DMIN
1. DAVERAGE
Calculates the average of values in a column that meet specific criteria.
Syntax
=DAVERAGE(database, field, criteria)
Example
=DAVERAGE(A1:D100,"Salary",F1:G2)
A1:D100
→
Full table including headers
"Salary" → Column to average
F1:G2
→
Criteria range
Returns the average salary matching the criteria.
2. DCOUNT
Counts numeric values in a column that meet criteria.
Syntax
=DCOUNT(database, field, criteria)
Example
=DCOUNT(A1:D100,"Salary",F1:G2)
Counts how many numeric Salary values satisfy the criteria.
Important:
Counts only numbers
If the column contains text, it will not count those cells
3. DMAX
Returns the maximum value in a column that matches criteria.
Syntax
=DMAX(database, field, criteria)
Example
=DMAX(A1:D100,"Salary",F1:G2)
Returns the highest salary that meets the criteria.
4. DMIN
Returns the minimum value in a column that matches criteria.
Syntax
=DMIN(database, field, criteria)
Example
=DMIN(A1:D100,"Salary",F1:G2)
Returns the lowest salary that meets the criteria.
Understanding the Arguments
1. database
The entire data table
Must include headers in the first row
Example: A1:D100
2. field
The column to perform the calculation on
Can be:
Column label in quotes → "Salary"
Column number
→
4
3. criteria
A separate range with conditions
Must include matching headers
Same row
→
AND condition
Different rows
→
OR condition
Summary Table
Function
Purpose
DAVERAGE
Average of matching records
DCOUNT
Count of numeric matching records
DMAX
Maximum value of matching records
DMIN
Minimum value of matching records
