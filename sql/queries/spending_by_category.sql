-- Query: Spending by Category (Per User, Per Month)
-- Purpose:
--   Aggregates expense transactions by category across all accounts
--   owned by each user and groups the results by month.
--
-- Notes:
--   - Expenses are stored as negative transaction values
--   - Categories are stored in a lookup table
--   - Filter by month by uncommenting the date condition

SELECT
  u.user_id,
  u.name,
  c.name,
  strftime('%Y-%m', t.date) AS month,
  ABS(SUM(t.amount)) AS total_spent
FROM
  transactions t
  JOIN categories c ON t.category_id = c.category_id
  JOIN accounts a ON t.account_id = a.account_id
  JOIN users u ON a.user_id = u.user_id
WHERE
  t.amount < 0
  -- AND strftime('%Y-%m', t.date) = '2025-10' -- uncomment for single month filter
GROUP BY
  u.user_id,
  u.name,
  c.name,
  month
ORDER BY
  u.user_id,
  month,
  total_spent DESC;