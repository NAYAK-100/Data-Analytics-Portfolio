# Chapter 9 - Writing Data to CSV and Excel with Pandas

**Source PDF:** advanced python.pdf

**Section:** Section 5 - Advanced Python

**PDF pages:** 22–23

---

Data analysis is incomplete until results are saved or shared. Often, your final output is not a plot or a
model, but a clean file that others can use.
Pandas makes exporting data simple and reliable.
Writing to a CSV File
Save a DataFrame as a CSV file:
df.to_csv("clean_data.csv", index=False)
index=False is commonly used to avoid writing row numbers.
Writing to an Excel File
Save a DataFrame to Excel:
df.to_excel("clean_data.xlsx", index=False)
This creates a single-sheet Excel file.
Writing Multiple Sheets to Excel
with pd.ExcelWriter("report.xlsx") as writer:
df_sales.to_excel(writer, sheet_name="Sales", index=False)
df_users.to_excel(writer, sheet_name="Users", index=False)
This is useful for reports and dashboards.
Appending Data to Existing Files
Append to a CSV file:
df.to_csv("log.csv", mode="a", header=False, index=False)
Use this carefully to avoid duplicate data.
Controlling Output Format
Change separator:
df.to_csv("data.csv", sep=";")
Control missing values:
df.to_csv("data.csv", na_rep="NA")
Saving Only What You Need
Always export:
only required columns
cleaned and validated data
Example:
df[["name", "price", "rating"]].to_csv("final_output.csv", index=False)
