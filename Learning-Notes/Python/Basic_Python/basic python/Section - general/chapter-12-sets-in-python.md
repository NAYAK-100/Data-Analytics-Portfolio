# Chapter 12 - Sets in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 31–34

---

Sets are used to store multiple values in a single variable.
A set does not allow duplicate values and does not maintain any specific order.
Sets are commonly used when you want unique elements.
Creating a Set
Sets are created using curly braces {} or the set() function.
numbers = {1, 2, 3, 4}
names = {"Alice", "Bob", "Charlie"}
To create an empty set, use set() .
empty_set = set()
Using {} creates an empty dictionary, not a set.
Unique Elements in a Set
Sets automatically remove duplicate values.
numbers = {1, 2, 2, 3, 3, 4}
print(numbers)
Accessing Set Elements
Sets do not support indexing or slicing because they are unordered.
To access elements, you must loop through the set.
items = {"apple", "banana", "orange"}
for item in items:
print(item)
Adding Elements to a Set
add()
Adds a single element to the set.
items = {"apple", "banana"}
items.add("orange")
update()
Adds multiple elements from another iterable.
items = {"apple", "banana"}
items.update(["orange", "mango"])
Removing Elements from a Set
remove()
Removes a specified element. Raises an error if the element does not exist.
items = {"apple", "banana"}
items.remove("banana")
discard()
Removes a specified element without raising an error.
items = {"apple", "banana"}
items.discard("grapes")
pop()
Removes and returns a random element.
items = {"apple", "banana", "orange"}
items.pop()
clear()
Removes all elements from the set.
items = {"apple", "banana"}
items.clear()
Set Operations
Sets support mathematical set operations.
Union
Combines elements from both sets.
a = {1, 2, 3}
b = {3, 4, 5}
result = a.union(b)
Intersection
Returns common elements between sets.
result = a.intersection(b)
Difference
Returns elements present in the first set but not in the second.
result = a.difference(b)
Symmetric Difference
Returns elements present in either set but not in both.
result = a.symmetric_difference(b)
Membership Testing
Use the in keyword to check if an element exists in a set.
items = {"apple", "banana", "orange"}
print("apple" in items)
Set Methods Summary
Common set methods include:
add()
update()
remove()
discard()
pop()
clear()
union()
intersection()
difference()
symmetric_difference()
Sets are Mutable
Sets can be modified after creation.
items = {"apple", "banana"}
items.add("orange")
Important Notes About Sets
Sets do not maintain order
Sets do not allow duplicate values
Sets do not support indexing
Elements in a set must be immutable
