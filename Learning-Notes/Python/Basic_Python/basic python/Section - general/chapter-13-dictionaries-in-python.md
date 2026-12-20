# Chapter 13 - Dictionaries in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 35–38

---

Dictionaries are used to store data in key value pairs.
Each key is linked to a value, making dictionaries ideal for structured data.
Dictionaries are one of the most important data structures in Python.
Creating a Dictionary
Dictionaries are created using curly braces {} with key value pairs separated by colons.
student = {
"name": "Harry",
"age": 25,
"city": "Delhi"
}
You can also create a dictionary using the dict() function.
student = dict(name="Harry", age=25, city="Delhi")
Accessing Dictionary Values
Values are accessed using keys.
print(student["name"])
print(student["age"])
Using a key that does not exist will cause an error.
Using get()
The get() method safely retrieves a value.
print(student.get("city"))
print(student.get("email"))
If the key does not exist, None is returned instead of an error.
Adding and Updating Values
You can add new key value pairs or update existing ones.
student["email"] = "test@gmail.com"
student["age"] = 26
Removing Dictionary Items
pop()
Removes a key and returns its value.
age = student.pop("age")
popitem()
Removes and returns the last inserted key value pair.
student.popitem()
del
Deletes a key value pair.
del student["city"]
clear()
Removes all items from the dictionary.
student.clear()
Dictionary Keys, Values, and Items
keys()
Returns all keys.
student.keys()
values()
Returns all values.
student.values()
items()
Returns key value pairs as tuples.
student.items()
Looping Through a Dictionary
Loop through keys
for key in student:
print(key)
Loop through values
for value in student.values():
print(value)
Loop through key value pairs
for key, value in student.items():
print(key, value)
Checking for Keys
Use the in keyword to check if a key exists.
print("name" in student)
Copying Dictionaries
copy()
Creates a shallow copy of the dictionary.
new_student = student.copy()
Updating Dictionaries
update()
Adds multiple key value pairs at once.
student.update({
"course": "Python",
"level": "Beginner"
})
Nested Dictionaries
Dictionaries can contain other dictionaries.
user = {
"id": 1,
"profile": {
"name": "Harry",
"email": "test@gmail.com"
}
}
Accessing nested values:
print(user["profile"]["email"])
Dictionary Characteristics
Keys must be unique
Keys must be immutable
Values can be of any data type
Dictionaries are mutable
