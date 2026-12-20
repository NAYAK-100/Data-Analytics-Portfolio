# Chapter 9 - Relative and Absolute References in Excel

**Source PDF:** basic excel.pdf

**Section:** Section 2 - Basic Excel for Data Analytics

**PDF pages:** 12–12

---

Quick Tip: You can create a new Excel sheet in Windows by right clicking on the desktop or inside a
folder, selecting New, then Microsoft Excel Worksheet.
What Are Relative References
Relative references change automatically when you copy a formula to another cell. Example: =A1+B1
becomes =A2+B2 when copied one row down.
What Are Absolute References
Absolute references stay fixed even when you copy the formula. Example: =$A$1+B1 keeps A1
constant everywhere.
The Dollar Symbol
The $ sign is used to lock a reference.
$A$1 locks both column A and row 1
$A1 locks the column only
A$1 locks the row only
What Happens When You Copy
Relative reference copied: Excel shifts the reference based on the new location. Formulas update
automatically.
Absolute reference copied: Excel keeps the locked part unchanged, so the formula always points
to the same cell.
This makes it easy to create formulas that adjust when needed or stay fixed when required.
