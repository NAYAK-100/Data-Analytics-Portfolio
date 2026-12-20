# Chapter 12 - DSUM List Function in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 32–33

---

Excel Navigation Tips
Before we move towards DSUM, let's quickly review some useful tips for navigating Excel efficiently.
1. View All Sheets
You can right click on the sheet navigation arrows (bottom left corner of Excel)
This will show a list of all sheets in the workbook
You can directly jump to any sheet from there
2. Use the fx Button
Click the fx button next to the formula bar
This opens the Function Arguments dialog box
It helps you fill in arguments step by step
Useful when you are unsure about formula syntax
DSUM Function Explained
DSUM is used to calculate the sum of values in a database that meet specific criteria.
Syntax
=DSUM(database, field, criteria)
Arguments
1. database
The entire table including headers
Example: A1:D100
The first row must contain column labels
2. field
The column you want to sum
You can write:
The column label in quotes → "Salary"
OR the column number
→
4
3. criteria
A separate range that contains conditions
Must include the same headers as the database
Defines which rows should be included in the sum
Example
If you want to sum the Salary of employees in Marketing:
=DSUM(A1:D100, "Salary", F1:F2)
Where:
A1:D100
→
Full database
"Salary" → Column to sum
F1:F2
→
Criteria range containing:
Header: Department
Value: Marketing
DSUM will add only the Salary values where Department = Marketing.
