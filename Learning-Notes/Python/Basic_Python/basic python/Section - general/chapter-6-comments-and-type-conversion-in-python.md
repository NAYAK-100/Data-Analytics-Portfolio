# Chapter 6 - Comments and Type Conversion in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 7–9

---

In the previous lecture, we learned about variables and data types.
Now we will cover two small but extremely important concepts that you will use all the time in data
analytics:
Comments
Type conversion
These concepts become even more important when you start working with AI generated code.
Comments in Python
Comments are written for humans, not for Python.
Python completely ignores comments while running the code.
They exist only to explain what the code is doing.
Single Line Comments
In Python, comments start with the # symbol.
# This stores the user's age
age = 25
The line starting with # will not be executed.
Why Comments Matter in Data Analytics
In real analytics work:
Code is read more times than it is written
You might revisit your code after weeks or months
AI generated code often needs explanation
Comments help you:
Understand the logic quickly
Modify AI generated code safely
Debug issues faster
Writing comments is a professional habit.
What is Type Conversion?
Type conversion means changing one data type into another.
This is extremely common when working with real data.
Converting String to Integer
Data coming from CSV files or user input is often in string format.
age = "25"
Even though it looks like a number, it is still a string.
To convert it into an integer:
age = int(age)
Now you can perform calculations on it.
Converting String to Float
Decimal values are converted using float() .
price = "1999.99"
price = float(price)
This is commonly used for prices, ratings, and averages.
Converting Number to String
Sometimes you need to convert numbers into strings, especially while generating reports or messages.
total = 500
message = "Total sales: " + str(total)
Common Errors in Type Conversion
Not every string can be converted into a number.
value = "abc"
int(value)
This will cause an error. Always validate your data before converting it. Later, we will handle such
cases using error handling.
