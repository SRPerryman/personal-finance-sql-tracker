SELECT
  u.user_id,
  u.name AS Client,
  t.transaction_id,
  c.name AS "Expense Type",
  t.date AS Date,
  t.amount,
  CASE
    WHEN t.amount < 0 THEN
      'Expense'
    ELSE
      'Income'
  END AS transaction_type
FROM
  transactions t
  JOIN categories c ON t.category_id = c.category_id
  JOIN accounts a ON t.account_id = a.account_id
  JOIN users u ON a.user_id = u.user_id
ORDER BY
  ABS(t.amount) DESC
  LIMIT 10;