# Chapter 4 - Built-in vs External Packages in Python

**Source PDF:** basic python.pdf

**Section:** General

**PDF pages:** 2–3

---

In the last lesson, we learned what Python packages are and how to install them using pip.
Now, let’s understand the difference between built-in and external packages, and how to use both in
real programs.
What Are Python Modules?
A module is a single Python file that contains reusable code such as: - Functions - Classes - Variables
Python uses modules to organize code and avoid writing the same logic again and again.
Example:
import math
Here, math is a module that provides mathematical functions.
A package is a collection of multiple related modules.
Built-in (Standard Library) Modules
Built-in modules come pre-installed with Python. You do not need to install them using pip.
They are part of Python’s Standard Library and are available as soon as Python is installed.
Examples of Built-in Modules
os – Interact with the operating system
sys – Work with Python runtime
math – Mathematical functions
External (Third-Party) Packages
External packages are not included with Python by default. They must be installed using pip.
These packages are created by the Python community and are widely used in real-world applications.
Examples of External Packages
pandas – Data analysis and manipulation
numpy – Numerical computing
matplotlib – Data visualization
Using an External Package (pandas)
Install Pandas
pip install pandas
If pip does not work:
python -m pip install pandas
Use Pandas in Python
import pandas as pd
data = {
"Name": ["Alice", "Bob", "Charlie"],
"Age": [24, 30, 28]
}
df = pd.DataFrame(data)
print(df)
Explanation:
pandas is imported using the alias pd
DataFrame is used to work with tabular data
Built-in vs External: Key Differences
Feature
Built-in Modules
External Packages
Installation
Comes with Python
Installed using pip
Internet Required
No
Yes (for installation)
Examples
os, math, sys
pandas, numpy, matplotlib
Usage
General-purpose tasks
Specialized tasks (data, ML, web)
Finding More Built-in Modules
Python provides a large number of built-in modules in its standard library. You can explore the
complete list here: https://docs.python.org/3/py-modindex.html
