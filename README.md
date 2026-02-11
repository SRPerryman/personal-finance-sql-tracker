# Personal Finance SQL Tracker

## Overview
This project is a personal finance tracking system designed to demonstrate **relational database design, SQL querying, and data analysis** using realistic financial data.

The system models how users manage multiple financial accounts (such as checking and savings), record transactions, and analyze spending behavior over time. All data is generated using a Python script and analyzed using SQL. A Power BI dashboard provides a visual summary of the analytics.

---

## Technologies Used
- **Python** – realistic CSV data generation
- **SQL (SQLite)** – relational modeling and analytics
- **Navicat 17 Lite** – database management and query execution
- **Power BI** – interactive visualizations
- **Git & GitHub** – version control and project documentation

---

## Data Model
The database follows a normalized, real-world structure:

- **Users** can own multiple accounts  
- **Accounts** belong to a single user  
- **Transactions** are linked to accounts  
- **Categories** are stored in a lookup table and referenced by integer IDs  

This design allows accurate aggregation of financial data across multiple accounts per user while maintaining data integrity.

---

## Implemented Features
- Python script to generate realistic mock financial data
- Structured datasets for:
  - Users
  - Accounts (e.g., checking, savings)
  - Categories (lookup table)
  - Transactions
- Support for multiple accounts per user
- Expense transactions stored as negative values and income as positive values
- Interactive Power BI dashboard displaying key analytics

---

## Analytical SQL Queries

### 1. Monthly Income vs Expenses (Per User)
Calculates monthly income, expenses, and net cash flow for each user by aggregating transactions across all linked accounts.

**SQL concepts demonstrated:**
- Conditional aggregation using `CASE WHEN`
- Grouping by user and time period
- Net cash flow calculations using signed transaction values

---

### 2. Top 10 Transactions (Per User)
Displays the top 10 transactions (largest absolute amounts) per user, indicating whether each transaction is income or expense.

**SQL concepts demonstrated:**
- Multi-table JOINs
- Conditional labeling (`CASE WHEN`)
- Sorting and limiting results

---

### 3. Spending by Category (% of Total, Per User, Per Month)
Breaks down user expenses by category for each month and calculates the percentage of total spending per category.

**SQL concepts demonstrated:**
- Window functions (`SUM() OVER(PARTITION BY ...)`)
- Aggregation and grouping
- Percentage calculations

---

### 4. Running Balance (Per User)
Calculates the running account balance for each user over time, based on transaction amounts.

**SQL concepts demonstrated:**
- Window functions for cumulative sums
- Date ordering for temporal analysis

---

### 5. Spending by Category (Total, Per User, Per Month)
Aggregates total spending per category for each user and month.

**SQL concepts demonstrated:**
- Grouping and aggregation
- Multi-table JOINs
- Date-based filtering

---

## Dashboard Screenshot


![Personal Finance Tracker Dashboard](images/Dashboard_main.png)

---

## How to Use
1. Run `generate_csv.py` to generate sample CSV data.
2. Import the generated CSV files into a SQLite database.
3. Execute the provided SQL queries to analyze spending patterns and cash flow trends.
4. Open the Power BI dashboard and use the slicers to filter by user or month.
5. (Optional) Modify queries or visuals to explore additional insights.

---

## Status
✅ Core schema, analytical queries, and Power BI dashboard implemented  
✅ Project Complete

---

## Author
**Shayne Perryman**
