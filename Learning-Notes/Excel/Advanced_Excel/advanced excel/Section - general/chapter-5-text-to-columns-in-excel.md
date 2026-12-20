# Chapter 5 - Text to Columns in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 10–13

---

Text to Columns is used to split data from one column into multiple columns using a delimiter or fixed
width.
Where to Find "Text to Columns" in Excel
Data tab → Data Tools → Text to Columns
You can also use the keyboard shortcut:
Alt + A + E
Two Modes of Text to Columns
It has two modes for splitting data:
1. Delimited
Splits data based on a separator such as:
Comma
Space
Tab
Semicolon
Custom character
2. Fixed Width
Splits data based on character positions that you manually define.
Example 1: Splitting Full Name
Sample Data
Paste into Excel starting at A1 :
FullName
Rohan Das
Aisha Khan
Arjun Mehta
COPY PASTE (TSV):
FullName
Rohan Das
Aisha Khan
Arjun Mehta
Steps
1. Select column A
Data
→
Text to Columns
2. Choose Delimited
3. Select Space
4. Click Finish
Result:
FirstName
LastName
Rohan
Das
Aisha
Khan
Arjun
Mehta
Example 2: Splitting CSV Data
Sample Data
RawData
P1001,Notebook,50
P1002,Pen,10
P1003,USB Cable,199
RawData P1001,Notebook,50 P1002,Pen,10 P1003,USB Cable,199
Steps
1. Select the column
Data
→
Text to Columns
2. Choose Delimited
3. Select Comma
4. Click Finish
Result:
ProductID
ProductName
Price
P1001
Notebook
50
P1002
Pen
10
P1003
USB Cable
199
Example 3: Fixed Width Split
Sample Data
Code
IND2025001
IND2025002
IND2025003
Code IND2025001 IND2025002 IND2025003
Assume:
First 3 characters = Country
Next 4 = Year
Last 3 = Serial
Steps
1. Select the column
Data
→
Text to Columns
2. Choose Fixed Width
3. Add break lines after 3 and 7 characters
4. Click Finish
Result:
Country
Year
Serial
IND
2025
001
IND
2025
002
IND
2025
003
