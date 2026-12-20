# Chapter 16 - The SUBTOTAL Function in Excel

**Source PDF:** advanced excel.pdf

**Section:** General

**PDF pages:** 41–42

---

The SUBTOTAL function is used to perform calculations on filtered data. It can automatically ignore
hidden rows depending on the function number you use.
Syntax
=SUBTOTAL(function_num, ref1, [ref2], ...)
Arguments
1. function_num A number that tells Excel which calculation to perform.
2. ref1 The range of cells you want to calculate.
3. [ref2] Optional additional ranges.
Function Numbers
SUBTOTAL supports different operations using numbers.
Basic Set which includes Manually Hidden Rows
Function
Number
AVERAGE
1
COUNT
2
COUNTA
3
MAX
4
MIN
5
SUM
9
Ignore Manually Hidden Rows
If you want to ignore both:
Filtered rows
Manually hidden rows
Use these numbers instead:
Function
Number
AVERAGE
101
COUNT
102
COUNTA
103
MAX
104
MIN
105
SUM
109
Example
Sum of Visible Salaries
=SUBTOTAL(9, D2:D100)
If you apply a filter, this will sum only the visible rows.
Average of Visible Salaries (Ignoring Hidden Rows)
=SUBTOTAL(101, D2:D100)
This ignores:
Filtered rows
Manually hidden rows
SUBTOTAL is ideal when you want calculations to automatically adjust based on filters applied to your
dataset.
