-- Defines transaction-level payment delay once, in whole calendar days.
-- Missing or invalid dates remain NULL; negative delays are retained for review.
CREATE OR REPLACE TABLE transaction_measures AS
SELECT
    source_file,
    transaction_id,
    transaction_date,
    payment_date,
    DATE_DIFF('day', transaction_date, payment_date) AS payment_delay_days
FROM clean_transactions;
