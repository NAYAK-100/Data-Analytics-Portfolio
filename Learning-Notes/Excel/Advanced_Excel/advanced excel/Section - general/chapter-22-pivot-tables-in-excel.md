# Chapter 22 - Pivot Tables in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 53–55

---

Pivot Tables are used to quickly summarize large datasets and generate reports without writing
multiple formulas. They allow you to analyze data by selecting fields and organizing them into rows,
columns, and values.
Why Pivot Tables Are Used
When working with large datasets, it can be difficult to manually calculate summaries.
For example, you may want to answer questions like:
What is the total salary for each country?
How many employees belong to a specific category?
What is the average value of a field?
You could write formulas such as DSUM, but if the question changes, the formulas also need to be
changed. Pivot Tables allow you to reorganize fields and generate different summaries instantly.
How to Create a Pivot Table
Navigate to:
Insert → PivotTable
Excel will automatically detect the data range and you will see two options:
New Worksheet
Existing Worksheet
Select New Worksheet and click OK. Excel will create an empty pivot table and open the PivotTable
Fields panel.
Pivot Table Layout
The PivotTable Fields panel contains four areas:
Filters
Columns
Rows
Values
You build a pivot table by dragging fields into these sections.
Rows organize data vertically
Columns organize data horizontally
Values perform calculations such as totals or averages
Filters allow filtering of the entire report
Example: Total Salary by Country
Let's try to understand how to use pivot tables with an example.
Paste the following dataset into Excel starting at A1 .
First Name
Last Name
Age
Gender
Country
Salary
Rohan
Sharma
25
Male
India
50000
Aisha
Khan
28
Female
India
60000
Liam
Brown
31
Male
Canada
65000
Emma
Wilson
29
Female
UK
70000
Noah
Taylor
26
Male
Australia
55000
First Name
Last Name
Age Gender
Country Salary
Rohan
Sharma
25
Male
India
50000
Aisha
Khan
28
Female
India
60000
Liam
Brown
31
Male
Canada
65000
Emma
Wilson
29
Female
UK
70000
Noah
Taylor
26
Male
Australia
55000
Steps
1. Select any cell inside the dataset
Go to Insert
→
PivotTable
2. Choose New Worksheet and click OK
3. Drag Country into the Rows section
4. Drag Salary into the Values section
Result
Excel automatically calculates the Sum of Salary for each country.
Example output:
Country
Sum of Salary
Australia
55000
Canada
65000
India
110000
UK
70000
Changing the Calculation Type
The calculation used in the Values area can be changed.
Right click the value field
→
Value Field Settings
You can choose different calculations such as:
Sum
Average
Max
Count
For example:
Sum calculates the total salary
Average calculates the average salary
Max shows the highest salary
Count counts how many records exist in that field
Removing Fields
You can easily remove fields from the pivot table if you no longer need them.
To remove a field from the pivot table:
Drag it out of the field area
or * Uncheck it from the PivotTable Fields panel
The pivot table will update immediately.
