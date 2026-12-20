# Chapter 20 - DAX Basics in Power BI

**Source PDF:** power bi.pdf

**Section:** General

**PDF pages:** 36–41

---

DAX stands for Data Analysis Expressions.
It is the formula language used in Power BI to perform calculations and derive insights from data.
Although DAX is similar to Excel formulas, it is specifically designed for Power BI.
Sample Dataset Used
In this lesson, we will be working with a sample dataset.
The dataset contains columns such as:
City
Category
Product
Quantity
Price
Revenue
The data is stored in a CSV file and imported into Power BI.
Importing CSV Data into Power BI
To import a CSV file:
1. Open Power BI Desktop.
2. Create a new blank report.
3. Click Get Data.
4. Select Text/CSV.
5. Choose the CSV file.
6. Click Load.
The dataset will be available for analysis inside Power BI.
Creating Your First DAX Measure
Measures are used to perform calculations on data in Power BI.
To create a measure:
1. Select the table.
2. Click New Measure.
3. Enter a DAX formula.
Example:
Total Revenue = SUM(Sales[Revenue])
This measure calculates the total revenue from the Revenue column.
Displaying a Measure in a Card Visual
A measure can be displayed using a Card visual.
For example:
Total Revenue = SUM(Sales[Revenue])
Dragging this measure into a Card visual displays the total revenue value.
Basic Aggregation Functions in DAX
Common aggregation functions demonstrated in this lesson are:
SUM()
COUNT()
DISTINCTCOUNT()
AVERAGE()
MAX()
MIN()
Finding Unique Cities
To count the number of unique cities:
Unique Cities = DISTINCTCOUNT(Sales[City])
This measure returns the number of distinct cities in the dataset.
DAX Measures vs Calculated Columns
A calculated column creates a value for every row.
Example:
Revenue = Price × Quantity
This calculation is performed separately for each row.
A DAX measure works on the dataset as a whole and returns summarized results without creating a
new column.
Renaming Tables
The dataset table can be renamed for better readability.
Example:
HarryKart E-commerce Data
↓
Sales
When a table is renamed, Power BI automatically updates existing DAX formulas that reference that
table.
Counting Total Orders
To count the total number of orders:
Total Orders = COUNT(Sales[OrderID])
This measure counts the Order IDs in the dataset.
Counting Unique Products
To count unique products:
Unique Products = DISTINCTCOUNT(Sales[Product])
This measure counts distinct product names instead of every occurrence.
Calculating Average Revenue
To calculate average revenue:
Average Revenue = AVERAGE(Sales[Revenue])
This measure returns the average revenue value and can be displayed in a Card visual.
Finding the Highest Sale
To determine the highest revenue value:
Highest Sale = MAX(Sales[Revenue])
This measure returns the maximum revenue recorded in the dataset.
Finding the Lowest Sale
To determine the lowest revenue value:
Lowest Sale = MIN(Sales[Revenue])
This measure returns the minimum revenue value in the dataset.
Using Existing Measures Inside Other Measures
DAX measures can reference other measures.
Example:
Revenue Per Order =
DIVIDE(
[Total Revenue],
[Total Orders]
)
Here, the measure divides Total Revenue by Total Orders to calculate revenue per order.
Filtering Calculations with CALCULATE
The CALCULATE() function performs calculations using specific conditions.
Example:
Delhi Revenue =
CALCULATE(
SUM(Sales[Revenue]),
Sales[City] = "Delhi"
)
Understanding the Formula
The formula contains:
1. An expression to calculate.
2. A filter condition.
Example:
Calculate Revenue
+
City = Delhi
Only rows where the city is Delhi are included in the calculation.
Important Note About Conditions
Inside DAX conditions, a single equals sign is used:
Sales[City] = "Delhi"
Not:
Sales[City] == "Delhi"
Using IF Statements in DAX
DAX can return text based on conditions.
Example:
Performance =
IF(
[Total Revenue] > 100000,
"Excellent",
"Performance Needs Improvement"
)
Logic
If Total Revenue > 100000
↓
Excellent
Otherwise
↓
Performance Needs Improvement
This measure can be displayed in a Card visual to show performance status.
