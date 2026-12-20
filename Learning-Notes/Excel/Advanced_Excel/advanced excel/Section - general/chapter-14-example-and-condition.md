# Chapter 14 - Example: AND Condition

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 36–37

---

DSUM with AND Criteria
In DSUM , when multiple conditions are written in the same row of the criteria range, Excel treats them
as AND conditions.
That means:
Same row
→
AND
Different rows
→
OR
Syntax
=DSUM(database, field, criteria)
database → Full table including headers
field → Column to sum (label in quotes or column number)
criteria → Range containing headers and conditions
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
Assume this is in A1:D5 .
Condition:
Department = Marketing AND Gender = Female
Criteria Range (F1:G2)
Department
Gender
Marketing
Female
Both conditions are written in the same row, so Excel applies AND logic.
Formula
=DSUM(A1:D5,"Salary",F1:G2)
This will sum salaries where:
Department is Marketing
AND Gender is Female
From the table, it will include:
50000 (Marketing, Female, India)
70000 (Marketing, Female, USA)
Total = 120000
Key Rule
Criteria Layout
Logic Applied
Same row
AND
Different rows
OR
