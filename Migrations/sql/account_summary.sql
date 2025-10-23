SELECT
    tt.transaction_id,
    tt.transaction_date,
    tt.account_number,
    tt.account_name,
    tt.debit_amount,
    tt.credit_amount,
    tt.is_valid_transaction,
    acc_summary.final_balance
FROM transformed_transactions AS tt
JOIN (
    SELECT
        account_name,
        SUM(debit_amount) - SUM(credit_amount) AS final_balance
    FROM transformed_transactions
    WHERE is_valid_transaction = 1
    GROUP BY account_name
) AS acc_summary
ON tt.account_name = acc_summary.account_name
WHERE tt.is_valid_transaction = 1
ORDER BY acc_summary.final_balance DESC, tt.transaction_date ASC;
