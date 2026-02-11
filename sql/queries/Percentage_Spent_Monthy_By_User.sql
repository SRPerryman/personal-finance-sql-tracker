SELECT
  u.user_id,
  u.name AS user_name,
  strftime('%Y-%m', t.date) AS month,
  c.name AS category_name,
  ABS(SUM(t.amount)) AS total_spent,
  ROUND(
    ABS(SUM(t.amount)) * 100.0 /
    SUM(ABS(SUM(t.amount))) OVER (
      PARTITION BY u.user_id, strftime('%Y-%m', t.date)
    ),
    2
  ) AS percent_of_spending
FROM transactions t
JOIN categories c ON t.category_id = c.category_id
JOIN accounts a ON t.account_id = a.account_id
JOIN users u ON a.user_id = u.user_id
WHERE t.amount < 0
GROUP BY
  u.user_id,
  u.name,
  month,
  c.name
ORDER BY
  u.user_id,
  month,
  total_spent DESC;

