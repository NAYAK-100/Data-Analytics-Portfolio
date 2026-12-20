# Chapter 8 - Performing Calculations in Excel

**Source PDF:** basic excel.pdf

**Section:** Section 2 - Basic Excel for Data Analytics

**PDF pages:** 11–11

---

Excel is often called calculator on steroids because it can perform calculations instantly on large
amounts of data.
Entering Formulas
All formulas start with an = sign.
Example using numbers: =10+20
Example using cell references: =A1+B1 When you double click the formula cell, Excel highlights
the referenced cells in different colors so you can check the formula easily.
AutoSum and Basic Functions
Excel provides built in functions for quick calculations:
SUM adds numbers
AVERAGE calculates the mean value
AutoSum button automatically selects a range and inserts a SUM formula
Fill Handle for Quick Calculations
The small square at the bottom right of a selected cell is called the Fill Handle. You can drag it to copy
a formula or pattern:
If you select 12 then drag, it may create a sequence like 13, 14, 15
If you select 1 and drag, it may repeat like 1, 1, 1, 1 depending on the pattern Excel recognizes
Copying Formulas
Excel uses relative references by default. When you copy a formula down, references change
automatically based on position.
Example: =A1+B1 becomes =A2+B2 in the next row
Use absolute references when you want a cell reference to stay fixed.
Use $ symbol Example: =$A$1+B1 keeps A1 constant when copying
