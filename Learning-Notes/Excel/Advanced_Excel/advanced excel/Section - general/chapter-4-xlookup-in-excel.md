# Chapter 4 - XLOOKUP in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 6–9

---

XLOOKUP is the modern replacement for VLOOKUP and HLOOKUP.
Why data analysts like XLOOKUP:
Exact match by default (no more "forgot to type FALSE")
Can look left or right (no column-index limitation)
Built-in if_not_found message
Can return multiple columns at once (spills automatically)
Can search from last to first (useful for "latest value" problems)
Note: XLOOKUP is available in Microsoft 365 and Excel 2021+. If you don't have it, use
VLOOKUP/HLOOKUP or INDEX + MATCH.
Syntax
=XLOOKUP(lookup_value, lookup_array, return_array,
[if_not_found], [match_mode], [search_mode])
lookup_value: the value to find
lookup_array: where to search (a single row/column)
return_array: what to return (must be the same size as lookup_array)
if_not_found (optional): what to show if there's no match
match_mode (optional):
0 exact match (default)
-1 exact or next smaller
1 exact or next larger
2 wildcard match ( * and ? )
search_mode (optional):
1 first-to-last (default)
-1 last-to-first (great for "latest record")
Sample data (Products)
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
Example 1: Basic exact match (ProductID -> Price)
If E2 contains a ProductID:
=XLOOKUP(E2, Products!$A$2:$A$6, Products!$D$2:$D$6, "Not found")
Example 2: Return multiple columns (spill)
If E2 contains a ProductID, this returns ProductName, Category, Price in one shot:
=XLOOKUP(E2, Products!$A$2:$A$6, Products!$B$2:$D$6, "Not found")
Example 3: Lookup to the left (ProductName -> ProductID)
VLOOKUP can't easily "look left", but XLOOKUP can.
If G2 has the ProductName:
=XLOOKUP(G2, Products!$B$2:$B$6, Products!$A$2:$A$6, "Not found")
Example 4: Approximate match for slabs (Score -> Grade)
Paste this into Excel (start in A1 ):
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
If the score is in D2 , then:
=XLOOKUP(D2, $A$2:$A$6, $B$2:$B$6, "Invalid", -1)
-1 means: exact match, or the next smaller boundary (so the slab table should be sorted ascending).
Example 5: Wildcard / partial text match
If the user types usb in J2 and you want to find the matching ProductID:
=XLOOKUP("*"&J2&"*", Products!$B$2:$B$6, Products!$A$2:$A$6, "Not found", 2)
match_mode = 2 enables wildcard matching.
Example 6: Get the latest value (last-to-first search)
This is very common in analytics: "give me the most recent price/status for this ID".
Paste this table into Excel (start in A1 ):
Date
ProductID
Price
2025-01-05
P1003
199
2025-02-10
P1003
179
2025-03-20
P1003
189
2025-01-15
P1004
499
2025-03-05
P1004
449
If your ProductID is in F2 , the last occurrence (from bottom) is:
=XLOOKUP(F2, $B$2:$B$6, $C$2:$C$6, "Not found", 0, -1)
Tip: If you sort this table by Date (oldest -> newest), the "last match" becomes the latest record.
Example 7: Two-way lookup (row + column)
Sometimes your data is a matrix (like "Product x Month"). XLOOKUP can handle this by nesting.
Paste this table into Excel (start in A1 ):
Product
Jan
Feb
Mar
P1001
120
150
180
P1002
90
70
95
P1003
40
55
60
If F1 has the Month (e.g., Feb ) and F2 has the Product (e.g., P1002 ):
=XLOOKUP($F$1, $B$1:$D$1, XLOOKUP($F$2, $A$2:$A$4, $B$2:$D$4))
