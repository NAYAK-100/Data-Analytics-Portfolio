# Chapter 23 - Referencing Data Across Worksheets in Excel

**Source PDF:** basic excel.pdf

**Section:** Section 2 - Basic Excel for Data Analytics

**PDF pages:** 27–27

---

Excel allows you to use data from one worksheet inside another worksheet within the same workbook.
Basic Cross Worksheet Reference
To reference a cell from another sheet, use:
=SheetName!CellReference
Example:
=Sheet2!A1
Using References in Formulas
You can perform calculations using cells from different sheets:
=Sheet1!A1 + Sheet2!A1
Referencing Ranges
You can also reference a full range from another worksheet:
=Sheet1!A1:A10
How Excel Helps You
Type = and switch to another sheet.
Click the required cell or range.
Excel automatically inserts the correct reference.
Important Notes
If the sheet name contains spaces, Excel adds quotes automatically:
='Sales Data'!B2
Renaming a sheet updates references automatically.
Cross worksheet referencing is useful for summaries, dashboards and keeping raw data separate from
calculations.
