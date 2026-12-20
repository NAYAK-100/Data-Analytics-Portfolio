# Chapter 18 - Generating Random Numbers in Excel

**Source PDF:** basic excel.pdf

**Section:** Section 2 - Basic Excel for Data Analytics

**PDF pages:** 22–22

---

Excel provides several functions to generate random numbers for testing and analysis.
RAND Function
=RAND() Returns a random decimal number between 0 and 1.
The value changes every time the worksheet recalculates.
RANDBETWEEN Function
=RANDBETWEEN(min, max) Returns a random whole number between the specified minimum and
maximum values.
Example: =RANDBETWEEN(10, 50)
RANDARRAY Function
=RANDARRAY(rows, columns, min, max, whole_number) Generates an array of random numbers.
Example: =RANDARRAY(5, 1, 1, 100, TRUE)
Random Number Using Min and Max Technique
You can generate a random number between any two values using:
=min + (RAND() * (max - min))
Example:
=10 + (RAND() * (50 - 10))
This returns a random decimal number between 10 and 50.
QuickTip: Selecting Data Quickly
Use Ctrl + Shift + Down Arrow to select all continuous data below the current cell.
