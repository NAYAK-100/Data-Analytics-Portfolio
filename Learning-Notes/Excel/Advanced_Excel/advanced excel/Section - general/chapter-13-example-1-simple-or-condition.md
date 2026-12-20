# Chapter 13 - Example 1: Simple OR Condition

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 34–35

---

DSUM with OR Criteria
In DSUM , each row in the criteria range represents an OR condition.
That means:
Same row
→
AND
Different rows
→
OR
Syntax
=DSUM(database, field, criteria)
Example Database
Department
Gender
Country
Salary
Marketing
Female
India
50000
Marketing
Male
USA
60000
Sales
Female
India
55000
Marketing
Female
USA
70000
Assume this table is in A1:D5 .
Condition:
Sum Salary where Department = Marketing OR Department = Sales
Criteria Range (F1:F3)
Department
Marketing
Sales
Formula
=DSUM(A1:D5,"Salary",F1:F3)
This adds salaries for both Marketing and Sales.
Example 2: OR with Multiple Conditions
Condition:
(Department = Marketing AND Country = India) OR (Department = Marketing AND Country = USA)
Criteria Range
Department
Country
Marketing
India
Marketing
USA
Formula
=DSUM(A1:D5,"Salary",F1:G3)
This works because:
Row 1
→
Marketing AND India
Row 2
→
Marketing AND USA
Different rows
→
OR
Important Rule to Remember
Structure
Meaning
Same row
AND
Different rows
OR
