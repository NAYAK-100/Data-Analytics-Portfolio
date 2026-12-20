# Chapter 10 - Lists in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 22–26

---

Lists are used to store multiple values in a single variable.
They are one of the most flexible and commonly used data structures in Python.
A list can store different types of data and can be modified after creation.
Creating a List
Lists are created using square brackets [] .
numbers = [1, 2, 3, 4]
names = ["Alice", "Bob", "Charlie"]
mixed = [1, "Python", 3.5, True]
Accessing List Elements
List elements are accessed using indexes.
items = ["apple", "banana", "orange"]
print(items[0])
print(items[2])
Indexing starts from 0 .
Negative Indexing
Negative indexes start from the end of the list.
items = ["apple", "banana", "orange"]
print(items[-1])
print(items[-2])
List Length
Use the len() function to get the number of elements in a list.
items = ["apple", "banana", "orange"]
count = len(items)
List Slicing
Slicing is used to extract part of a list.
items = ["apple", "banana", "orange", "mango"]
print(items[1:3])
print(items[:2])
print(items[2:])
Modifying List Elements
Lists are mutable, which means their values can be changed.
items = ["apple", "banana", "orange"]
items[1] = "grapes"
Adding Elements to a List
append()
Adds an element to the end of the list.
items = ["apple", "banana"]
items.append("orange")
insert()
Inserts an element at a specific index.
items = ["apple", "banana"]
items.insert(1, "orange")
extend()
Adds multiple elements from another list.
items = ["apple", "banana"]
more_items = ["orange", "mango"]
items.extend(more_items)
Removing Elements from a List
remove()
Removes the first occurrence of a value.
items = ["apple", "banana", "orange"]
items.remove("banana")
pop()
Removes and returns an element at a given index. If no index is provided, it removes the last element.
items = ["apple", "banana", "orange"]
items.pop()
items.pop(0)
clear()
Removes all elements from the list.
items = ["apple", "banana"]
items.clear()
Finding Elements in a List
index()
Returns the index of the first occurrence of a value.
items = ["apple", "banana", "orange"]
position = items.index("banana")
count()
Counts how many times a value appears in the list.
items = ["apple", "banana", "apple"]
count = items.count("apple")
Sorting Lists
sort()
Sorts the list in ascending order.
numbers = [3, 1, 4, 2]
numbers.sort()
To sort in reverse order:
numbers.sort(reverse=True)
sorted()
Returns a new sorted list without modifying the original list.
numbers = [3, 1, 4, 2]
new_list = sorted(numbers)
Reversing a List
reverse()
Reverses the order of elements in the list.
items = ["apple", "banana", "orange"]
items.reverse()
Copying Lists
copy()
Creates a shallow copy of the list.
items = ["apple", "banana"]
new_items = items.copy()
Checking Membership
Use the in keyword to check if an element exists in a list.
items = ["apple", "banana", "orange"]
print("apple" in items)
Lists are Mutable
Lists can be modified after creation.
items = [1, 2, 3]
items[0] = 10
