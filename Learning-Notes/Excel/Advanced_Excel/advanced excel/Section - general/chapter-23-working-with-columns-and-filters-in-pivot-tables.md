# Chapter 23 - Working with Columns and Filters in Pivot Tables

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 56–58

---

Columns and Filters in Pivot Tables help organize and control how your summarized data is displayed.
They allow you to present the same dataset in different ways depending on the analysis you want to
perform.
Creating a Pivot Table
First, create a pivot table from your dataset.
Navigate to:
Insert → PivotTable
Excel will detect the dataset automatically.
Choose:
New Worksheet
Click OK to create the pivot table.
Opening the Field List
If the field list is not visible:
PivotTable Analyze → Field List
This will open the PivotTable Fields panel, where you can manage all fields used in the pivot table.
Default Behavior of Values
When fields are placed in the Values area, Excel automatically chooses the calculation type.
Numeric fields are summarized using Sum
Text fields are summarized using Count
For example:
If Salary is added to Values, Excel calculates the Sum of Salary
If a text field is added, Excel counts how many records exist
Changing the Calculation
You can change how a value is calculated.
Steps
1. Right click the value inside the pivot table
2. Click Value Field Settings
3. Select the calculation you want
Common options include:
Sum
Count
Average
Max
Min
Using the Columns Field
The Columns area places a field across the top of the pivot table. Instead of grouping data vertically, it
splits the results into separate columns. This helps compare categories side by side.
For example, if Gender is placed in Columns, the pivot table creates separate columns for Male and
Female values.
Using the Filters Field
The Filters area allows you to filter the entire pivot table using a selected field. When a field is placed
in Filters, a dropdown appears above the pivot table. You can choose a specific category and the pivot
table will update to show only that selection.
Pivot tables are flexible and can be arranged in many ways. How you place fields in Rows, Columns,
Values, and Filters depends on the question you want the data to answer.
The structure of the pivot table determines the story the data tells.
Renaming Value Fields
Sometimes the default field names are not very readable.
For example, Excel may display:
Sum of Salary
You can rename this to something more descriptive, like:
Total Salary
Steps
1. Right click the value field
2. Click Value Field Settings
3. Edit the Custom Name field
4. Click OK
This allows you to give clearer labels to the values shown in the pivot table.
