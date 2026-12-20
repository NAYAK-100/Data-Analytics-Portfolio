# Chapter 2 - VLOOKUP in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 1–3

---

VLOOKUP stands for Vertical Lookup. It searches for a value in the first column of a table and returns
a value from a column to the right (same row).
In data analytics, VLOOKUP is commonly used to:
match IDs (ProductID, EmployeeID, CustomerID) across tables
bring in attributes like category, price, region, manager, etc.
enrich raw datasets before building pivots/charts
Syntax
=VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])
lookup_value: the value you want to find (e.g., P1003 )
table_array: the lookup table range (the lookup column must be the first column of this range)
col_index_num: which column to return (1 = first column of table_array )
range_lookup:
FALSE = exact match (most common)
TRUE (or omitted) = approximate match (requires sorted lookup column)
Example 1: Exact match (ProductID -> Price)
Step 1: Create a Products table
Paste this into Excel (start in cell A1 on a sheet named Products ):
ProductID
ProductName
Category
Price
P1001
Notebook
Stationery
50
P1002
Pen
Stationery
10
P1003
USB Cable
Electronics
199
P1004
Mouse
Electronics
499
P1005
Water Bottle
Lifestyle
299
Step 2: Create an Orders table
Paste this into another sheet named Orders (start in cell A1 ):
OrderID
ProductID
Qty
O-001
P1003
2
O-002
P1001
5
O-003
P1004
1
O-004
P1002
10
O-005
P9999
1
Step 3: Use VLOOKUP to fetch the Price
In Orders!D1 type Price , then in Orders!D2 :
=VLOOKUP(B2, Products!$A$2:$D$6, 4, FALSE)
Now add a Total column:
In Orders!E1 type Total
In Orders!E2 :
=C2*D2
Handle "not found" cleanly
To show a friendly message instead of #N/A :
=IFNA(VLOOKUP(B2, Products!$A$2:$D$6, 4, FALSE), "Product not found")
If your Excel doesn't have IFNA , you can use:
=IFERROR(VLOOKUP(B2, Products!$A$2:$D$6, 4, FALSE), "Product not found")
Example 2: Approximate match (Score -> Grade)
Approximate match is useful for slabs (grades, tax brackets, discount tiers).
Important rules:
the lookup column must be sorted ascending
use TRUE (or omit the last argument)
Paste this table into Excel (start in A1 ):
MinScore
Grade
0
F
50
D
60
C
70
B
85
A
If a student's score is in D2 , then:
=VLOOKUP(D2, $A$2:$B$6, 2, TRUE)
If D2 = 73 , the result is B (because 70 is the nearest lower boundary).
Example 3: Make VLOOKUP safer with MATCH (dynamic column number)
Hardcoding col_index_num breaks when someone inserts/reorders columns.
If you want to return the column whose header is written in H1 (like Price or Category ):
=VLOOKUP($B2, Products!$A$1:$D$6, MATCH($H$1, Products!$A$1:$D$1, 0), FALSE)
Common mistakes (and quick fixes)
Getting wrong results? Make sure you used FALSE for exact matches.
Formula changes when you copy it? Lock the table range using $ (press F4).
Lookup not matching even though it "looks" the same? Check for extra spaces and data type issues
(number stored as text).
Need to look left? VLOOKUP can't. Use XLOOKUP (recommended) or INDEX + MATCH .
