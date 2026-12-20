# Chapter 5 - NumPy Basics and Why NumPy Exists

**Source PDF:** advanced python.pdf

**Section:** Section 5 - Advanced Python

**PDF pages:** 11–13

---

The Problem NumPy Solves
Python lists are flexible, but they are not designed for large numerical data.
SLOW
Operations become slow on large datasets.
MEMORY
Lists consume more memory than NumPy
arrays.
LOOPS
Most calculations require explicit loops.
SOLUTION
NumPy provides a faster and more efficient
way to work with numbers.
What NumPy Really Is
NUMERIC ARRAYS
Stores large collections of numbers efficiently.
FIXED TYPES
Uses fixed data types for better performance.
VECTORIZED
Performs operations on entire arrays at once.
BENEFIT
Less code, better readability, and faster
execution.
Python List vs NumPy Array
Python list:
data = [1, 2, 3, 4]
result = []
for x in data:
result.append(x * 2)
NumPy array:
import numpy as np
data = np.array([1, 2, 3, 4])
result = data * 2
Same result, less code, and much faster for large datasets.
Creating NumPy Arrays
import numpy as np
a = np.array([10, 20, 30])
b = np.zeros(5)
c = np.ones(3)
d = np.arange(1, 6)
ARRAY()
Creates an array from existing values.
ZEROS()
Creates an array filled with zeros.
ONES()
Creates an array filled with ones.
ARANGE()
Creates evenly spaced numbers within a range.
Vectorized Operations
NumPy allows operations on entire arrays:
a = np.array([1, 2, 3])
a + 10
a * 2
a > 1
No explicit loops are required. These operations are fast and efficient.
Basic Useful Operations
a.sum()
a.mean()
a.max()
a.min()
SUM()
Returns the total of all values.
MEAN()
Calculates the average value.
MAX()
Returns the largest value.
MIN()
Returns the smallest value.
Two and Three Dimensional Arrays
matrix = np.array([[1, 2], [3, 4]])
tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
2D ARRAY
Represents data in rows and columns, similar to
a table or matrix.
3D ARRAY
Represents multiple matrices stacked together,
often called a tensor.
