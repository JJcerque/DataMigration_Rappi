CREATE TABLE IF NOT EXISTS transformed_transactions AS
SELECT
    j.transaction_id,
    j.transaction_date,
    j.account_number,
    a.account_name,
    CASE WHEN j.amount > 0 THEN j.amount ELSE 0 END AS debit_amount,
    CASE WHEN j.amount < 0 THEN ABS(j.amount) ELSE 0 END AS credit_amount,
    CASE 
        WHEN strftime('%Y', j.transaction_date) = '2024'
        AND a.account_number IS NOT NULL
        THEN 1
        ELSE 0
    END AS is_valid_transaction
FROM journal_entries j
LEFT JOIN accounts a
    ON j.account_number = a.account_number;
