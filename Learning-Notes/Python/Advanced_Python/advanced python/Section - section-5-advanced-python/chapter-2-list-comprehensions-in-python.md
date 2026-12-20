# Chapter 2 - List Comprehensions in Python

**Source PDF:** advanced python.pdf

**Section:** Section 5 - Advanced Python

**PDF pages:** 3–5

---

When working with data, you often:
transform values
filter values
create new collections from old ones
List comprehensions are a clean and readable way to do this.
Basic List Comprehension
Instead of writing a loop:
numbers = [1, 2, 3, 4, 5]
squared = []
for x in numbers:
squared.append(x * x)
You can write:
squared = [x * x for x in numbers]
Same logic, less noise.
Filtering Data
You can add conditions inside a comprehension.
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [x for x in numbers if x % 2 == 0]
This pattern is very common in data processing.
Transforming Text Data
names = [" Ali ", "Sara ", " JOHN"]
clean_names = [name.strip().lower() for name in names]
This is how raw data is cleaned before analysis.
Dictionary Comprehensions
You can create dictionaries the same way.
items = ["apple", "banana", "cherry"]
prices = [0.5, 0.3, 0.2]
price_dict = {item: price for item, price in zip(items, prices)}
Also you can filter items like this:
scores = {"math": 80, "science": 90, "english": 75}
passed = {k: v for k, v in scores.items() if v >= 80}
Useful when:
filtering records
remapping keys or values
Set Comprehensions
Set comprehensions remove duplicates automatically.
values = [1, 2, 2, 3, 3, 4]
unique_squares = {x * x for x in values}
This is helpful when you only care about unique results.
Nested Comprehensions
pairs = [(x, y) for x in [1, 2] for y in [3, 4]]
Use this sparingly. If it hurts readability, use a normal loop.
When NOT to Use Comprehensions
Avoid comprehensions when:
logic becomes hard to read
there are multiple side effects
debugging becomes difficult
Readability matters more than clever code.
