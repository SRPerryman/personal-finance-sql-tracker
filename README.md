# Personal Finance SQL Tracker

## Overview
This project is a personal finance tracking system designed to demonstrate **relational database design, SQL querying, and data analysis** using realistic financial data.

The system models how users manage multiple financial accounts (such as checking and savings), record transactions, and analyze spending behavior over time. All data is generated using a Python script and analyzed using SQL.

---

## Technologies Used
- **Python** – realistic CSV data generation
- **SQL (SQLite)** – relational modeling and analytics
- **Navicat 17 Lite** – database management and query execution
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

---

## Analytical SQL Queries

### 1. Spending by Category (Per User, Per Month)
Aggregates expense transactions by category across all accounts owned by each user and groups the results by month.

**SQL concepts demonstrated:**
- Multi-table JOINs
- Lookup tables and normalization
- Date-based aggregation
- Conditional filtering of expenses



---

### 2. Monthly Income vs Expenses (Per User)
Calculates monthly income, expenses, and net cash flow for each user by aggregating transactions across all linked accounts.

**SQL concepts demonstrated:**
- Conditional aggregation using `CASE WHEN`
- Grouping by user and time period
- Net cash flow calculations using signed transaction values


---

## How to Use
1. Run `generate_csv.py` to generate sample CSV data.
2. Import the generated CSV files into a SQLite database.
3. Execute the provided SQL queries to analyze spending patterns and cash flow trends.
4. (Optional) Modify queries to filter by specific users or months.

---

## Planned Enhancements
- SQL schema (`CREATE TABLE`) scripts
- Database views for reusable analytics
- Indexing and performance considerations
- Optional dashboard or reporting integration (Power BI, Tableau, or Excel)

---

## Status
✅ Core schema and analytical queries implemented  
🚧 Actively expanding features and documentation

---

## Author
**Shayne Perryman**
