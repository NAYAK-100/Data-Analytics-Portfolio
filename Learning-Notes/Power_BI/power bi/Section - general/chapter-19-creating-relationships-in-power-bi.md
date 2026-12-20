# Chapter 19 - Creating Relationships in Power BI

**Source PDF:** power bi.pdf

**Section:** General

**PDF pages:** 32–35

---

In real-world projects, data is rarely stored in a single table.
Instead, information is usually spread across multiple tables.
For example:
Customers Table
CustomerID
CustomerName
1
Harry
2
Amit
3
Sara
Orders Table
OrderID
CustomerID
Amount
101
1
500
102
1
700
103
2
300
Here, the customer names are stored in one table, while order information is stored in another.
Power BI needs a way to understand how these tables are connected.
This is where relationships come in.
What is a Relationship?
A relationship is a connection between two tables based on a common column.
In the example above:
Customers[CustomerID]
↓
Orders[CustomerID]
The CustomerID column exists in both tables.
Power BI uses this common column to connect the tables together.
Why are Relationships Important?
Relationships allow Power BI to:
Combine data from multiple tables
Create accurate reports
Enable filtering across tables
Build meaningful visualizations
Without relationships, Power BI treats each table separately and cannot correctly connect related
information.
Opening Model View
To create relationships:
1. Open Power BI Desktop
2. Click on Model View
Model View displays all tables and their connections in a visual format.
This is where relationships are created and managed.
Creating a Relationship
To create a relationship:
1. Locate the common column in both tables
2. Drag the column from one table to the matching column in another table
Example:
Customers[CustomerID]
↓
Orders[CustomerID]
Power BI automatically creates the relationship.
A line appears between the two tables indicating that they are now connected.
Understanding One-to-Many Relationships
The most common type of relationship in Power BI is the One-to-Many Relationship.
Consider the following:
Customers Table
CustomerID
1
2
3
Orders Table
CustomerID
1
1
1
2
A customer appears only once in the Customers table but can appear multiple times in the Orders
table.
This means:
One Customer
↓
Many Orders
This is called a One-to-Many Relationship.
Examples:
Customer
→
Orders
Product
→
Sales
Department
→
Employees
Most Power BI projects use one-to-many relationships.
How Relationships Affect Visualizations
Once relationships are created, Power BI can combine information from different tables.
For example:
A table visual can display:
Customer Name
Total Sales
Harry
1200
Amit
300
Even though customer names and sales values are stored in different tables.
This becomes possible because Power BI understands the relationship between the tables.
Active Relationships
When a relationship is created, Power BI marks it as an Active Relationship.
An active relationship is automatically used by Power BI when creating reports and visualizations.
In Model View, active relationships appear as solid lines between tables.
Real-World Example
A typical business dashboard may contain multiple tables:
Customers
Products
Orders
Employees
Regions
Relationships connect these tables together and allow Power BI to generate meaningful insights.
Without relationships:
Filters may not work correctly
Totals may become inaccurate
Visualizations may show incorrect results
