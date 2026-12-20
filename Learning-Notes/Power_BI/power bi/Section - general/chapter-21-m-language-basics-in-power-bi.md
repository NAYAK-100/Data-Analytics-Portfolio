# Chapter 21 - M Language Basics in Power BI

**Source PDF:** power bi.pdf

**Section:** General

**PDF pages:** 42–46

---

When working with Power Query, every transformation you perform is recorded as a series of steps.
These steps are stored behind the scenes as code written in M Language.
Power BI automatically generates this code whenever you transform data.
Importing Data for Transformation
Instead of directly loading data into Power BI, you can choose to transform it first.
To do this:
1. Click Get Data.
2. Select Text/CSV.
3. Choose the dataset.
4. Click Transform Data instead of Load.
This opens the Power Query Editor, where data transformations can be performed.
Understanding Applied Steps
When data is imported and transformed, Power Query records every action as an applied step.
For example:
Source
↓
Promoted Headers
↓
Changed Type
These steps are visible in the Applied Steps pane.
Examples of transformations include:
Promoting headers
Changing data types
Removing rows
Adding columns
Other data-cleaning operations
Why M Language is Useful
Suppose another dataset has exactly the same structure but different values.
Instead of manually repeating every transformation, the same set of steps can be reused.
Power BI stores all transformation logic in M Language, making it possible to:
View transformation code
Reuse transformation logic
Share transformation steps with others
Opening the Advanced Editor
To view the M Language code:
1. Open Power Query Editor.
2. Click Advanced Editor.
The Advanced Editor displays all applied steps as M Language code.
What is M Language?
M Language is the language used by Power Query to perform data transformations.
Just like Python, JavaScript, Java, and other programming languages have their own syntax, M
Language also has its own syntax.
You do not need to memorize every detail of M Language syntax, but understanding the basics can
help you read and modify Power Query transformations.
Understanding Let and In
The foundation of M Language is based on two keywords:
let
Steps
in
Final Result
Let
The let section contains all the transformation steps that Power Query performs.
Examples include:
Importing data
Promoting headers
Changing data types
Removing rows
In
The in section specifies the final result that should be returned.
Power Query executes all steps defined in the let section and returns the result specified after in .
Example Transformation Flow
A simple transformation process may look like this:
Source
↓
Promoted Headers
↓
Changed Type
In the Changed Type step, columns can be assigned appropriate data types.
For example:
Column
Data Type
Order ID
Int64
Date
Date
City
Text
Category
Text
Product
Text
Quantity
Int64
Price
Int64
Revenue
Int64
These transformations are represented as M Language code inside the Advanced Editor.
Understanding Pound (#) and Double Quotes
While reading M Language code, you may notice syntax like:
#"Promoted Headers"
This does not represent a comment.
Power Query automatically uses # and double quotes when step names contain:
Spaces
Special characters
For example:
#"Promoted Headers"
#"Changed Type"
These are simply step names, not comments.
Writing Comments in M Language
M Language supports both single-line and multi-line comments.
Single-Line Comment
// This is a comment
Multi-Line Comment
/* This is a
multi-line
comment */
Comments are ignored when the code is executed.
Using ChatGPT with M Language
Since Power Query transformations are stored as M Language code, the code can be copied and
shared with tools such as ChatGPT.
For example, you can ask:
Remove the top 3 rows from this M Language code and return the updated code.
ChatGPT can modify the code and return an updated version.
The updated code can then be pasted back into the Advanced Editor to apply the new transformation.
This can be useful when making changes to existing Power Query transformations without manually
editing every step.
