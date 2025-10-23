SELECT
    transaction_id,
    SUM(debit_amount) AS total_debit,
    SUM(credit_amount) AS total_credit
FROM transformed_transactions
GROUP BY transaction_id
HAVING ABS(SUM(debit_amount) - SUM(credit_amount)) > 0
ORDER BY transaction_id
LIMIT 10;
