# Chapter 3 - HLOOKUP in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 4–5

---

HLOOKUP stands for Horizontal Lookup. It searches for a value in the top row of a table and returns a
value from a row below (same column).
HLOOKUP is less common than VLOOKUP because most datasets in Excel are stored vertically
(headers in the first row, data down rows). But it's still useful when your table is organized across
columns (months across the top, KPIs in rows, etc.).
Syntax
=HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])
lookup_value: the value to find in the first row (example: Mar )
table_array: the table range (the lookup row must be the first row of this range)
row_index_num: which row to return (1 = first row of table_array )
range_lookup:
FALSE = exact match
TRUE (or omitted) = approximate match (first row must be sorted)
Example 1: Get a KPI for a given month (exact match)
Paste this into Excel (start in cell A1 ):
Metric
Jan
Feb
Mar
Apr
Revenue
12000
15000
11000
18000
Units
320
410
295
500
Profit
2500
3400
2100
4200
Fetch revenue for March
=HLOOKUP("Mar", $A$1:$E$4, 2, FALSE)
Explanation:
It finds Mar in the first row ( A1:E1 )
Then returns the value from the 2nd row of the range (Revenue row)
Make it dynamic (Month + Metric)
If G1 has the month (e.g., Apr ) and G2 has the metric (e.g., Profit ), then:
=HLOOKUP($G$1, $A$1:$E$4, MATCH($G$2, $A$1:$A$4, 0), FALSE)
MATCH($G$2, $A$1:$A$4, 0) returns the correct row number inside the table (Revenue = 2, Units =
3, Profit = 4).
Example 2: Approximate match (slabs across the top)
Approximate match is useful when the top row contains breakpoints (tiers/slabs).
Important rules:
the first row must be sorted ascending
use TRUE (or omit the last argument)
Paste this table into Excel (start in A1 ):
0
10000
25000
50000
100000
0%
2%
3%
4%
5%
If monthly sales are in D2 , then the commission rate is:
=HLOOKUP(D2, $A$1:$E$2, 2, TRUE)
If D2 = 42000 , the result is 3% (nearest lower breakpoint is 25000).
Quick notes
If your data is vertical, prefer VLOOKUP (older) or XLOOKUP (modern).
XLOOKUP can also do "horizontal lookups" by using a row as the lookup/return arrays.
