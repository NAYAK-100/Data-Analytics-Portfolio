# Chapter 19 - Creating Dynamic Formulas using Data Validation in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 47–48

---

You can make a DSUM formula dynamic by linking it to a Data Validation drop-down.
When the selected value changes, the result updates automatically.
Example Data
Country
Salary
India
50000
USA
60000
India
55000
Canada
70000
Assume this table is in A1:B5 .
Step 1: Create Criteria
In D1:D2 :
Country
India
Step 2: Apply Data Validation
Select cell D2 .
Go to:
Data → Data Validation
Allow: List
Source: Select the Country column ( A2:A5 )
Now D2 has a drop-down list of countries.
Step 3: Use DSUM Formula
Now in 'D3' enter the formula:
=DSUM(A1:B5,"Salary",D1:D2)
If you select:
India
→
Total = 105000
USA
→
Total = 60000
Canada
→
Total = 70000
When the drop-down value changes, the formula result changes automatically. This is how you can
create dynamic formulas using Data Validation in Excel.
