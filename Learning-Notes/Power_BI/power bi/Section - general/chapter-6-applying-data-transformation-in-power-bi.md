# Chapter 6 - Applying Data Transformation in Power BI

**Source PDF:** power bi.pdf

**Section:** General

**PDF pages:** 5–9

---

Raw datasets are rarely clean and ready for analysis.
In real-world projects, data often contains:
Missing values
Duplicate records
Incorrect headers
Wrong data types
Unnecessary rows and columns
Formatting inconsistencies
Before building dashboards or visualizations, the data must first be cleaned and transformed.
Power BI provides a powerful tool called the Power Query Editor that helps perform these
transformations without writing code.
Opening the Power Query Editor
After importing a dataset into Power BI:
1. Click on Transform Data
This opens the Power Query Editor where all cleaning and preprocessing operations are performed.
Every transformation applied inside the Query Editor gets stored as a step, making the process
repeatable and organized.
Renaming Columns
Column names should always be clear and meaningful.
Datasets sometimes contain confusing column names such as:
Column1
Unnamed
Product_ID_123
These names make analysis difficult.
To rename a column:
1. Double-click the column name
2. Type the new name
3. Press Enter
Promoting Headers
Sometimes Power BI imports the first row as normal data instead of column headers.
This creates issues because the actual header names appear inside the dataset itself.
To fix this:
1. Go to the Home tab
2. Click on Use First Row as Headers
Power BI converts the first row into proper column names.
Keeping Rows
In some cases, only a specific portion of the dataset is required.
For example:
Keeping only the top 100 rows for testing
Keeping recent records only
Keeping a sample dataset for analysis
Power BI allows filtering and keeping only required rows. This helps reduce unnecessary data and
improves performance during analysis.
Removing Rows
Datasets often contain unwanted rows such as:
Blank rows
Extra titles
Notes
Invalid records
These rows should be removed before analysis.
To remove rows:
Go to Home
→
Remove Rows
1. Choose the required option
Examples:
Remove Top Rows
Remove Bottom Rows
Remove Blank Rows
Cleaning unwanted rows improves dataset quality.
Removing Duplicates
Duplicate records can create incorrect analysis and misleading insights.
Example:
If the same transaction appears multiple times, total sales calculations become inaccurate.
Power BI allows removing duplicates from selected columns.
To remove duplicates:
1. Select one or more columns
2. Right-click
3. Choose Remove Duplicates
If multiple columns are selected, Power BI removes duplicate combinations across those columns.
Example:
City
Product
Delhi
Phone
Delhi
Phone
Mumbai
Laptop
After removing duplicates:
City
Product
Delhi
Phone
Mumbai
Laptop
This ensures cleaner and more reliable analysis.
Going Back to the Query Editor
Even after loading the dataset, transformations can still be modified later.
To reopen the Query Editor:
1. Click on Transform Data
This allows updating or adding new transformation steps anytime.
Using Locale to Identify US Dates
Date formats vary across countries.
Example:
US Format
→
MM/DD/YYYY
Indian Format
→
DD/MM/YYYY
Sometimes Power BI misinterprets dates because of regional formatting differences.
To correctly identify US dates:
1. Right-click the column
2. Select Change Type > Using Locale
3. Choose the correct data type
4. Select the locale: English (United States)
This ensures dates are interpreted correctly during analysis.
Replacing Errors
Datasets may contain error values because of:
Invalid calculations
Incorrect data types
Missing values
Conversion issues
These errors can break visualizations and calculations.
Power BI allows replacing errors with valid values.
To replace errors:
1. Select the column
2. Go to Transform
3. Click Replace Values
4. Choose Replace Errors
Example replacements:
Replace with 0
Replace with Null
Replace with custom values
This helps maintain clean and consistent datasets for reporting and analysis.
