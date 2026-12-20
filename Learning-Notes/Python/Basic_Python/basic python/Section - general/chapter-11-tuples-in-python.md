# Chapter 11 - Tuples in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 27–30

---

Tuples are used to store multiple values in a single variable, similar to lists.
The key difference is that tuples are immutable, which means their values cannot be changed after
creation.
Tuples are commonly used when the data should remain constant.
Creating a Tuple
Tuples are created using parentheses () .
numbers = (1, 2, 3)
names = ("Alice", "Bob", "Charlie")
mixed = (1, "Python", 3.5, True)
Single Element Tuple
A tuple with one element must include a trailing comma.
single = (5,)
Without the comma, Python will treat it as a normal value.
Accessing Tuple Elements
Tuple elements are accessed using indexes.
items = ("apple", "banana", "orange")
print(items[0])
print(items[2])
Indexing starts from 0 .
Negative Indexing
Negative indexes start from the end of the tuple.
items = ("apple", "banana", "orange")
print(items[-1])
print(items[-2])
Tuple Length
Use the len() function to get the number of elements in a tuple.
items = ("apple", "banana", "orange")
count = len(items)
Tuple Slicing
Slicing is used to extract part of a tuple.
items = ("apple", "banana", "orange", "mango")
print(items[1:3])
print(items[:2])
print(items[2:])
Tuples are Immutable
Tuples cannot be modified after creation.
items = ("apple", "banana", "orange")
items[1] = "grapes"
This will cause an error.
Tuple Methods
Tuples have fewer built in methods compared to lists.
count()
Returns the number of times a value appears in the tuple.
items = ("apple", "banana", "apple")
count = items.count("apple")
index()
Returns the index of the first occurrence of a value.
items = ("apple", "banana", "orange")
position = items.index("banana")
Looping Through a Tuple
You can loop through tuple elements using a for loop.
items = ("apple", "banana", "orange")
for item in items:
print(item)
Tuple Packing and Unpacking
Packing
Multiple values can be packed into a tuple.
data = 10, 20, 30
Unpacking
Tuple values can be unpacked into separate variables.
a, b, c = data
Converting Between List and Tuple
You can convert a tuple to a list and vice versa.
items = ("apple", "banana")
items_list = list(items)
items_tuple = tuple(items_list)
When to Use Tuples
When data should not change
When you want to protect values from modification
When returning multiple values from a function
