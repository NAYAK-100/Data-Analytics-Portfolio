# Chapter 5 - Variables and Data Types in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 4–6

---

Before this, we have already installed Python, set up VS Code, and understood how packages work.
Now we start with the core of Python.
This lecture is extremely important because almost everything in data analytics is built on variables
and data types.
What is a Variable?
A variable is simply a container that stores a value.
Think of it like a labeled box.
The label is the variable name and the item inside the box is the value.
Example
age = 25
Here:
age is the variable
25 is the value stored inside it
Another example:
name = "Harry"
Now Python remembers that name holds the value "Harry" .
In Python, you do not need any special keyword to create a variable. Just write the name, use = and
assign a value.
What are Data Types?
A data type tells Python what kind of value a variable is holding.
In real life:
Age is a number
Name is text
Price can be a decimal
Python follows the same logic.
Integer (int)
Integers are whole numbers without decimals.
students = 100
orders = 45
Integers are commonly used for counts and quantities.
Float (decimal numbers)
Floats are numbers that contain decimals.
price = 2999.99
rating = 4.5
In data analytics, floats are used for prices, averages, percentages, and measurements.
String (text data)
Text values in Python are called strings. Anything written inside single or double quotes is a string.
city = "Delhi"
email = "harry@gmail.com"
Strings are heavily used for names, cities, emails, and categories.
Boolean (True or False)
Boolean values represent logical conditions.
They can have only two values:
True
False
is_active = True
is_paid = False
Booleans are very common in analytics for flags and conditions.
How Python Identifies Data Types
Python automatically detects the data type of a value.
You do not need to specify it manually.
You can check the data type using the type() function:
type(age)
type(name)
