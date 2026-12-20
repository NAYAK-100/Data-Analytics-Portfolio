# Chapter 17 - Data Validation in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 43–44

---

Data Validation is used to control what type of data users can enter into a cell. It helps maintain data
integrity and prevents errors by restricting input to specific types, ranges, or lists.
How to Open Data Validation
We can access it from:
Data tab → Data Tools → Data Validation
Creating a Basic Dropdown in Excel
Let's create a dropdown list for selecting a department.
Example
We want to create a dropdown for Department selection.
First, type the list anywhere in the sheet:
IT
HR
Sales
Marketing
Steps
1. Select the cell where you want the dropdown (for example, A1 )
Go to Data tab
→
Data Validation
2. In the Settings tab:
3. Allow: List
4. Source: Select the cells where you typed the list
5. Click OK
Result
A dropdown arrow appears in the selected cell
Users can only choose from the given options
Creating Whole Number Min–Max Validation
Let's create a validation that allows only whole numbers between 0 and 100.
Steps
1. Select the cells (for example, B1:B10 )
Go to Data tab
→
Data Validation
2. In Settings:
3. Allow: Whole Number
4. Data: Between
5. Minimum: 0
6. Maximum: 100
7. Click OK
Result
Only numbers between 0 and 100 can be entered
If a value outside this range is entered, Excel shows an error message
