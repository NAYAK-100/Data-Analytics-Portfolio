# Chapter 16 - Filters in Power BI

**Source PDF:** power bi.pdf

**Section:** General

**PDF pages:** 27–28

---

Filters in Power BI are used to display only specific data based on selected conditions.
They help users focus on particular values, categories, dates, or ranges without changing the entire
dataset.
Unlike slicers, filters can be applied at different levels.
Types of Filters in Power BI
Power BI provides different types of filters:
Filters on this visual
Filters on this page
Filters on all pages
Each filter level affects the report differently.
Filters on This Visual
Visual-level filters affect only one selected visual.
1. Select a visual
2. Open the Filters pane
3. Add a field to Filters on this visual
4. Choose the required values
Example: Filtering a chart to display sales data only for April.
In this example, the Month field is added to the visual-level filter.
After selecting April, only that particular visual updates to show April data.
Other visuals on the page remain unchanged.
Using Date Filters
Date fields can also be used inside filters.
1. Select the visual
2. Add the Date or Month field to the filter area
3. Choose the required dates or months
Example: Viewing data only for January, February, and March.
This helps analyze first-quarter performance separately.
Basic Filtering
Basic filtering allows users to manually select values from a list.
Examples:
Selecting specific months
Selecting particular categories
Selecting certain dates
Only the selected values appear in the visual.
Top N Filtering
Power BI also supports Top N filtering.
This is used to display top or bottom values based on a measure.
Example: Showing top-selling categories based on sales amount.
Removing Filters
Filters can be cleared or removed anytime from the Filters pane.
Once removed, the visual returns to showing complete data.
Difference Between Slicers and Filters
Slicers
Filters
Visible directly on the report canvas
Applied through the Filters pane
Used mainly for interactive filtering
Used for more controlled filtering
Usually affects multiple visuals
Can affect one visual, one page, or all pages
Easier for end users to interact with
Commonly used while designing reports
