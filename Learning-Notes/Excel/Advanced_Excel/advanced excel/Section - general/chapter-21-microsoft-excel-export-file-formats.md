# Chapter 21 - Microsoft Excel Export File Formats

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 50–52

---

When exporting data from Microsoft Excel, several file formats are available. Each format has different
capabilities, limitations, and compatibility considerations. Understanding these differences is important
when sharing data, integrating with other systems, or preserving formatting and formulas.
1. XLS (Excel 97–2003 Workbook)
Overview
.xls is the legacy Excel file format used in versions of Excel before 2007. It is based on a binary
format.
Key Features
Supports multiple worksheets
Preserves formulas, formatting, charts, and pivot tables
Compatible with older versions of Excel
Can contain macros
Limitations
Maximum 65,536 rows and 256 columns per sheet
Larger file sizes compared to modern formats
Limited compatibility with modern tools and systems
Considered deprecated for new workflows
When to Use
When compatibility with very old Excel versions (pre-2007) is required.
2. XLSX (Excel Workbook)
Overview
.xlsx is the default Excel format introduced in Excel 2007. It uses the Office Open XML standard.
Key Features
Supports multiple worksheets
Preserves formulas, formatting, tables, charts, and pivot tables
Supports up to 1,048,576 rows and 16,384 columns
More efficient storage due to ZIP-based compression
Compatible with most modern spreadsheet tools (Excel, Google Sheets, LibreOffice)
Limitations
Does not support macros
Slightly heavier to parse programmatically than CSV
Some older systems cannot read it without conversion
When to Use
For most Excel workflows
When you need formatting, formulas, charts, or multiple sheets
3. CSV (Comma-Separated Values)
Overview
.csv is a plain text format used to store tabular data where each row is on a new line and values are
separated by commas (or other delimiters).
Key Features
Extremely simple and lightweight
Widely supported across programming languages and software
Ideal for data exchange and data pipelines
Easily readable in text editors
Limitations
Only one sheet (no multiple worksheets)
No formatting (fonts, colors, borders are lost)
No formulas
No charts or pivot tables
No data types (everything is treated as text)
Special characters, commas, or quotes may require escaping
Encoding issues may occur if not saved as UTF-8
Example
Name,Age,City
Alice,25,Delhi
Bob,30,Mumbai
Charlie,28,Bangalore
When to Use
Data transfer between systems or programming languages
Importing data into databases
Machine learning and data processing pipelines
Quick Comparison
Feature
XLS
XLSX
CSV
Multiple Sheets
Yes
Yes
No
Formatting
Yes
Yes
No
Formulas
Yes
Yes
No
Charts / Pivot Tables
Yes
Yes
No
Macros
Yes
No
No
File Type
Binary
XML-based
Plain Text
Row Limit
65,536
1,048,576
No strict format limit
File Size
Larger
Smaller
Smallest
Practical Rule of Thumb
Use XLSX for normal Excel work.
Use CSV when sharing data with software, databases, or code.
Use XLS only when compatibility with very old Excel versions is necessary.
