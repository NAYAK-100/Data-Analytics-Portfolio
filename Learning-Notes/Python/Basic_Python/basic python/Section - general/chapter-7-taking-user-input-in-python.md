# Chapter 7 - Taking User Input in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 10–11

---

In many real world programs, data does not always come from files or databases.
Sometimes, the user needs to provide input while the program is running.
Python provides a simple way to take input from the user using the input() function.
The input() Function
The input() function pauses the program and waits for the user to type something.
name = input()
Whatever the user types is stored in the variable name .
Taking Input with a Prompt Message
You can guide the user by showing a message inside input() .
name = input("Enter your name: ")
This improves usability and avoids confusion.
Important Note About Input Data Type
By default, all input taken using input() is a string.
Even if the user enters a number, Python will treat it as text.
age = input("Enter your age: ")
type(age)
The data type of age will be str .
Converting User Input to Integer
If you want to perform calculations, you must convert the input.
age = int(input("Enter your age: "))
Now age can be used in numeric operations.
Converting User Input to Float
For decimal values, use float() .
price = float(input("Enter product price: "))
This is common for prices, ratings, and measurements.
Using User Input in Calculations
quantity = int(input("Enter quantity: "))
price = float(input("Enter price: "))
total = quantity * price
print("Total amount:", total)
Common Input Errors
If the user enters invalid data, the program will crash.
age = int(input("Enter age: "))
If the user types text instead of a number, an error will occur.
Handling such cases will be covered later using error handling.
