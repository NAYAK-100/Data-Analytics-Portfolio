# Chapter 6 - Pandas Basics

**Source PDF:** advanced python.pdf

**Section:** Section 5 - Advanced Python

**PDF pages:** 14–16

---

The Problem Pandas Solves
Real-world data is often large, messy, and stored in files. Managing it with only Python lists and
dictionaries quickly becomes difficult.
TABULAR
Most data is organized in rows and columns.
MESSY
Missing or inconsistent values are common.
FILES
Data is usually stored in CSV, Excel, or
databases.
SOLUTION
Pandas makes working with structured data
simple and efficient.
What Pandas Really Is
Pandas provides a powerful data structure called a DataFrame.
TABLE
Looks similar to a spreadsheet.
ROWS & COLUMNS
Organizes data into rows and columns.
COLUMN NAMES
Keeps data aligned using column labels.
COLUMN OPERATIONS
Lets you work with entire columns at once.
Think of it as a spreadsheet controlled with Python code.
Creating a DataFrame
From a dictionary:
import pandas as pd
data = {
"name": ["Ali", "Sara", "John"],
"marks": [85, 90, 78]
}
df = pd.DataFrame(data)
KEYS
Each dictionary key becomes a column.
VALUES
Each list becomes the data for that column.
Looking at the Data
Before analyzing data, inspect it first.
df.head()
df.info()
df.describe()
HEAD()
Shows the first few rows.
INFO()
Displays columns, data types, and missing
values.
DESCRIBE()
Generates summary statistics for numeric
columns.
PURPOSE
Understand the dataset before performing
analysis.
Selecting Data
Select a single column:
df["marks"]
Select multiple columns:
df[["name", "marks"]]
SINGLE COLUMN
Returns one column from the DataFrame.
MULTIPLE COLUMNS
Returns a new DataFrame containing selected
columns.
Rows and Index
Every row in a DataFrame has an index. By default, it starts from 0.
DEFAULT INDEX
Automatically assigned as 0, 1, 2, ...
ALIGNMENT
Helps Pandas match rows during operations.
IDENTIFICATION
Makes accessing and updating rows easier.
BEGINNER TIP
You usually don't need to change the index
initially.
Why Pandas Is Used for Data Work
LOAD DATA
Read CSV, Excel, JSON, and database files.
CLEAN DATA
Handle missing values and fix inconsistent
data.
ANALYZE
Perform calculations on entire columns quickly.
ORGANIZE
Keep data readable, structured, and easy to
explore.
This is why Pandas is the foundation of most data analysis workflows.
