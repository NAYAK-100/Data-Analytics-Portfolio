# Chapter 15 - Variance and Standard Deviation

**Source PDF:** business analysis.pdf

**Section:** Section 10 - Probability & Statistics for Data Analytics

**PDF pages:** 30–32

---

Averages tell us the central value of data, but they do not tell us how spread out the data is. Two
datasets can have the same mean but behave very differently.
Variance and standard deviation help us understand the variability or spread of data.
Why Spread Matters
Consider two datasets:
Dataset A: 30, 30, 30, 30, 30
Dataset B: 10, 20, 30, 40, 50
Both have the same mean of 30, but:
Dataset A is completely consistent
Dataset B is highly spread out
This difference is what variance and standard deviation capture.
Variance
Variance measures how far each value is from the mean, on average.
Steps to calculate variance:
1. Find the mean
2. Subtract the mean from each value
3. Square the differences
4. Take the average of those squared differences
Variance gives a sense of overall spread, but the values are squared, which makes interpretation less
intuitive.
Standard Deviation
Standard deviation is the square root of variance.
This brings the value back to the same unit as the original data, making it easier to understand.
Sample Calculation
Consider the dataset: 10, 20, 30, 40, 50
1. Mean = (10 + 20 + 30 + 40 + 50) / 5 = 30
2. Differences from mean: -20, -10, 0, 10, 20
3. Squared differences: 400, 100, 0, 100, 400
4. Variance = (400 + 100 + 0 + 100 + 400) / 5 = 200
5. Standard Deviation = √200 ≈ 14.14
Intuition
Low standard deviation means data points are close to the mean
High standard deviation means data points are spread out
Example:
If average delivery time is 30 minutes:
Standard deviation of 2 minutes means deliveries are very consistent
Standard deviation of 15 minutes means delivery times are unpredictable
Real World Examples
Business Example
Two companies have the same average revenue per day:
Company A: stable revenue every day
Company B: huge ups and downs
Standard deviation helps identify which business is more consistent and predictable.
User Behavior Example
Average session time is 5 minutes:
Low standard deviation means most users behave similarly
High standard deviation means some users leave immediately while others stay much longer
When to Use Which?
Use variance and standard deviation to understand consistency
Use them to compare datasets with the same mean
Use them to detect volatility or instability in data
Mean vs Standard Deviation
Mean tells you what is typical.
Standard deviation tells you how reliable that typical value is.
As a data analyst, both are equally important for making informed decisions.
