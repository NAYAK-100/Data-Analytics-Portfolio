# Chapter 9 - Find and Replace in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 23–25

---

Find and Replace is used to quickly search for specific data in a worksheet and replace it with new
data.
How to Use "Find and Replace" Feature in Excel
You can use the keyboard shortcuts:
Ctrl + F  (Find)
Ctrl + H  (Replace)
Or you can navigate to:
Home tab → Editing → Find & Select → Find
For replacing values:
Home tab → Editing → Find & Select → Replace
Example 1: Using Find
Sample Data
Paste the below data into Excel starting at A1 :
Name
Department
Rohan
IT
Aisha
HR
Arjun
IT
Meera
Sales
Name
Department
Rohan
IT
Aisha
HR
Arjun
IT
Meera
Sales
Steps
1. Press Ctrl + F
2. Type IT
3. Click Find Next
Result:
Excel highlights the first cell containing IT
Clicking Find Next moves to the next match
Example 2: Using Replace
Our goal is to replace IT with Information Technology
Steps
1. Press Ctrl + H
2. In Find what, type IT
3. In Replace with, type Information Technology
4. Click Replace
Result:
Only the currently selected match is replaced
You can click Replace again for the next occurrence
Example 3: Replace All
If you want to replace all occurrences at once, we can use the Replace All option.
Steps
1. Press Ctrl + H
2. Type IT in Find what
3. Type Information Technology in Replace with
4. Click Replace All
Result:
Excel will show a message like:
2 replacements made.
All matching entries in the selected range or worksheet are updated at once.
Example 4: Find and Replace by Color Code
We can also search and replace cells based on their formatting, such as background color.
Sample Scenario
Suppose some cells in the Department column are highlighted in Yellow, and you want to replace only
those highlighted cells.
Steps to Find by Color:
1. Press Ctrl + F
2. Click Options >>
3. In Find what, leave it blank (if searching by color only)
4. Click the Format button next to Find
5. Choose Choose Format From Cell or you can directly select the Yellow color from the options
6. Click Find All to see all cells with that color
Result:
Excel finds only cells with the selected color
Replacement is applied only to those formatted cells
Steps to Replace by Color:
1. Press Ctrl + H
2. Click Options >>
3. In Find what, leave it blank
4. Click the Format button next to Find
5. Choose Choose Format From Cell or you can directly select the Yellow color from the options
6. In Replace with, type the new value (e.g., Information Technology )
7. Click Replace All
Result: * Only the cells with the Yellow background are replaced with the new value * Other cells
remain unchanged
