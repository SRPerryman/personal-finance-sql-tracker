SELECT
  t.date as Date,
  u.name AS Client,
  SUM(t.amount) OVER (
    PARTITION BY u.user_id
    ORDER BY t.date
  ) AS "Running Balance"
FROM transactions t
JOIN accounts a ON t.account_id = a.account_id
JOIN users u ON a.user_id = u.user_id
ORDER BY t.date;
