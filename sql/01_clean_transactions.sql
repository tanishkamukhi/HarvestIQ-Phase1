-- Builds one clean analytical row per source purchase row from raw_transactions.
-- Removes direct contact fields, preserves source text for audit, and parses dates/numbers
-- only when their complete value matches an accepted format. It does not deduplicate rows.
CREATE OR REPLACE TABLE clean_transactions AS
SELECT
    NULLIF(TRIM(TXN_NO), '') AS transaction_id,
    regexp_extract(filename, '[^/\\\\]+$') AS source_file,
    NULLIF(TRIM(TYPE), '') AS transaction_type,
    NULLIF(TRIM(PARTY_CODE), '') AS party_code,
    NULLIF(TRIM(VILLAGE), '') AS village,
    NULLIF(TRIM(VARIETY), '') AS variety,
    NULLIF(TRIM(GRADE), '') AS grade,
    NULLIF(TRIM(QTY), '') AS quantity_raw,
    CASE
        WHEN regexp_full_match(TRIM(QTY), '[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\\.[0-9]*)?|[+-]?\\.[0-9]+')
        THEN TRY_CAST(REPLACE(TRIM(QTY), ',', '') AS DECIMAL(18, 4))
    END AS quantity,
    NULLIF(TRIM(UNIT), '') AS unit,
    NULLIF(TRIM(RATE), '') AS rate_raw,
    CASE
        WHEN regexp_full_match(TRIM(RATE), '[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\\.[0-9]*)?|[+-]?\\.[0-9]+')
        THEN TRY_CAST(REPLACE(TRIM(RATE), ',', '') AS DECIMAL(18, 4))
    END AS rate,
    NULLIF(TRIM(AMOUNT), '') AS amount_raw,
    CASE
        WHEN regexp_full_match(TRIM(AMOUNT), '[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\\.[0-9]*)?|[+-]?\\.[0-9]+')
        THEN TRY_CAST(REPLACE(TRIM(AMOUNT), ',', '') AS DECIMAL(18, 2))
    END AS amount,
    NULLIF(TRIM(MARKET), '') AS market,
    NULLIF(TRIM(TXN_DATE), '') AS transaction_date_raw,
    TRY_STRPTIME(NULLIF(TRIM(TXN_DATE), ''), [
        '%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y', '%d-%b-%y', '%d-%b-%Y'
    ])::DATE AS transaction_date,
    NULLIF(TRIM(PAY_DATE), '') AS payment_date_raw,
    TRY_STRPTIME(NULLIF(TRIM(PAY_DATE), ''), [
        '%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y', '%d-%b-%y', '%d-%b-%Y'
    ])::DATE AS payment_date,
    NULLIF(TRIM(MOISTURE), '') AS moisture_raw,
    CASE
        WHEN LOWER(TRIM(MOISTURE)) = 'high' THEN 12.00::DECIMAL(6, 2)
        WHEN regexp_full_match(TRIM(MOISTURE), '[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\\.[0-9]*)?%?|[+-]?\\.[0-9]+%?')
        THEN TRY_CAST(REPLACE(REPLACE(TRIM(MOISTURE), '%', ''), ',', '') AS DECIMAL(6, 2))
    END AS moisture_percent,
    COALESCE(LOWER(TRIM(MOISTURE)) = 'high', FALSE) AS high_moisture_flag,
    CASE
        WHEN LOWER(TRIM(MOISTURE)) = 'high' THEN 'HIGH_ASSUMED_12_FLAG'
        WHEN NULLIF(TRIM(MOISTURE), '') IS NULL THEN 'MISSING'
        WHEN regexp_full_match(TRIM(MOISTURE), '[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\\.[0-9]*)?%?|[+-]?\\.[0-9]+%?') THEN 'NUMERIC'
        ELSE 'INVALID'
    END AS moisture_validation_status,
    NULLIF(TRIM(DEDUCTION_KG), '') AS deduction_raw
FROM raw_transactions;
