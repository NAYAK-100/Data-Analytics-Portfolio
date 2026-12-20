# Chapter 14 - Averages that Actually Matter

**Source PDF:** business analysis.pdf

**Section:** Section 10 - Probability & Statistics for Data Analytics

**PDF pages:** 28–29

---

In data analysis, averages help us summarize large amounts of data into a single representative value.
However, not all averages tell the same story. Choosing the wrong one can lead to misleading
conclusions.
The three most commonly used averages are Mean, Median, and Mode.
Mean
The mean is what most people refer to as the average. It is calculated by adding all values and dividing
by the number of values.
Mean = (Sum of all values) / (Number of values)
Example: If salaries are 20k, 25k, 30k, 35k, 40k
Mean = (20 + 25 + 30 + 35 + 40) / 5 = 30k
The mean works well when data is evenly distributed and does not contain extreme values.
Problem with mean: If one value is very high or very low, it can distort the result.
Example with outlier: 20k, 25k, 30k, 35k, 200k
Mean = 62k
This suggests a typical salary of 62k, which is misleading.
Median
The median is the middle value when the data is arranged in order.
Example: 20k, 25k, 30k, 35k, 40k
Median = 30k
Example with outlier: 20k, 25k, 30k, 35k, 200k
Median = 30k
The median is not affected by extreme values and often gives a better representation of typical data.
Mode
The mode is the value that appears most frequently.
Example: 10, 20, 20, 30, 40
Mode = 20
Mode is useful for categorical data and for identifying the most common value.
When to Use What
Use mean when data is evenly distributed and does not have outliers
Use median when data is skewed or contains extreme values
Use mode when you want to find the most common value or are working with categories
Real World Insight
In many real datasets such as income, sales, or user behavior, data is often skewed.
Using mean alone can lead to incorrect conclusions.
For example: - Average salary reported using mean may look higher than what most people actually
earn - Median often gives a more realistic picture
