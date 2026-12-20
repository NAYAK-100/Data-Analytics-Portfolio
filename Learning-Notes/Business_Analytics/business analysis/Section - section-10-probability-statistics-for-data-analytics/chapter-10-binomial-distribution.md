# Chapter 10 - Binomial Distribution

**Source PDF:** business analysis.pdf

**Section:** Section 10 - Probability & Statistics for Data Analytics

**PDF pages:** 18–19

---

What is the Binomial Distribution?
The binomial distribution models the number of successes in a fixed number of independent
yes/no experiments, where each has the same probability of success.
Think of this:
Toss a coin 10 times
What’s the probability of getting exactly 6 heads?
That’s a binomial problem.
Key Ingredients:
n = number of trials (e.g., 10 tosses)
p = probability of success (e.g., 0.5 for heads)
x = number of successes (e.g., 6 heads)
Plain Text Formula:
P(X = x) = C(n, x) × p^x × (1 - p)^(n - x)
Where:
C(n, x) is "n choose x" = combinations = number of ways to pick x successes out of n
p^x is the probability of x successes
(1 - p)^(n - x) is the probability of the remaining being failures
Example:
10 coin tosses, what's the probability of exactly 6 heads?
n = 10
x = 6
p = 0.5
$$ P(6 heads) = C(10, 6) * 0.5^6 * 0.5^4 = 210 * (0.015625) * (0.0625) ≈ 0.205 $$
So there's a \~20.5% chance you'll get exactly 6 heads in 10 tosses.
When to Use:
Email campaign: Will 40 out of 100 people click the link?
Quality check: How many out of 10 products will be defective?
A/B testing: Will 60 out of 200 visitors convert?
Summary:
Concept
Value
Type
Discrete
Formula
P(X = x) = C(n, x) * p^x * (1 - p)^(n - x)
Python
scipy.stats.binom.pmf(x, n, p)
Used for
Count of successes in repeated trials
