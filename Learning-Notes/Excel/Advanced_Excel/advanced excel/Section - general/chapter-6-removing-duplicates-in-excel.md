# Chapter 6 - Removing Duplicates in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 14–17

---

Remove Duplicates is used to eliminate repeated values from a dataset so that only unique records
remain.
How to use "Remove Duplicates" Feature in Excel
Navigate to:
Data tab → Data Tools → Remove Duplicates
You can also use the keyboard shortcut:
Alt + A + M
How It Works
When you use Remove Duplicates, Excel:
Checks selected columns
Identifies duplicate rows
Keeps the first occurrence
Deletes all repeated entries
You can choose one or multiple columns to check for duplication.
Example 1: Removing Duplicate Names
Sample Data
Paste the below data into Excel starting at A1 :
Name
Rohan Das
Aisha Khan
Rohan Das
Arjun Mehta
Aisha Khan
Name Rohan Das Aisha Khan Rohan Das Arjun Mehta Aisha Khan
Steps
1. Select column A
Data
→
Remove Duplicates
2. Ensure Name is checked
3. Click OK
Result:
Name
Rohan Das
Aisha Khan
Arjun Mehta
Excel will show a message like:
2 duplicate values found and removed.
3 unique values remain.
Example 2: Remove Duplicate Rows
Sample Data
OrderID
Customer
Amount
1001
Rohan
500
1002
Aisha
300
1001
Rohan
500
1003
Arjun
700
OrderID Customer Amount 1001 Rohan 500 1002 Aisha 300 1001 Rohan 500
1003 Arjun 700
Steps
1. Select the entire table
Data
→
Remove Duplicates
2. Keep all columns checked
3. Click OK
Result:
OrderID
Customer
Amount
1001
Rohan
500
1002
Aisha
300
1003
Arjun
700
Here, the entire duplicated row was removed.
Example 3: Remove Duplicates Based on One Column Only
Sometimes you want to remove duplicates based on a single column but keep other data.
Sample Data
Email
Name
City
rohan@email.com
Rohan
Delhi
aisha@email.com
Aisha
Mumbai
rohan@email.com
Rohan D
Pune
arjun@email.com
Arjun
Jaipur
Email Name City rohan@email.com Rohan Delhi aisha@email.com Aisha
Mumbai rohan@email.com Rohan D Pune arjun@email.com Arjun Jaipur
Goal: Keep only one entry per Email
Steps
1. Select the entire table
Data
→
Remove Duplicates
2. Uncheck all columns
3. Check only Email
4. Click OK
Result:
Email
Name
City
rohan@email.com
Rohan
Delhi
aisha@email.com
Aisha
Mumbai
arjun@email.com
Arjun
Jaipur
Excel keeps the first occurrence of each email and removes the rest.
