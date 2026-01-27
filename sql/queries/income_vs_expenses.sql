-- Query: Monthly Income vs Expenses (Per User)
-- Purpose:
--   Calculates monthly income, expenses, and net cash flow for
--   each user by aggregating transactions across all linked accounts.
--
-- Notes:
--   - Income is stored as positive values
--   - Expenses are stored as negative values

SELECT
  u.user_id,
  u.name,
  STRFTIME('%Y-%m', t.date) AS month,
  SUM(CASE WHEN t.amount > 0 THEN t.amount ELSE 0 END) AS income,
  ABS(SUM(CASE WHEN t.amount < 0 THEN t.amount ELSE 0 END)) AS expenses,
  SUM(t.amount) AS net_cash_flow
FROM
  users u
  JOIN accounts a ON u.user_id = a.user_id
  JOIN transactions t ON a.account_id = t.account_id
GROUP BY
  u.user_id,
  u.name,
  month
ORDER BY
  u.user_id,
  month;