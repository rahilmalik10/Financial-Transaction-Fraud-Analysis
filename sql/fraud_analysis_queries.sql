SELECT
    category,
    COUNT(*) AS total_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(SUM(is_fraud) * 100.0 / COUNT(*), 2) AS fraud_rate
FROM transactions
GROUP BY category
ORDER BY fraud_rate DESC;


SELECT
    DATE(trans_date_trans_time) AS transaction_date,
    COUNT(*) AS total_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(SUM(is_fraud) * 100.0 / COUNT(*), 2) AS fraud_rate
FROM transactions
GROUP BY DATE(trans_date_trans_time)
ORDER BY fraud_transactions DESC
LIMIT 10;


SELECT
    category,
    COUNT(*) AS high_value_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(AVG(amt), 2) AS average_amount
FROM transactions
WHERE amt > 500
GROUP BY category
ORDER BY fraud_transactions DESC;


SELECT
    category,
    COUNT(*) AS rapid_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(AVG(amt), 2) AS average_amount
FROM transactions
WHERE time_delta_seconds > 0
AND time_delta_seconds <= 300
GROUP BY category
ORDER BY fraud_transactions DESC;


SELECT
    DATE(trans_date_trans_time) AS transaction_date,
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amt), 2) AS daily_spending,
    SUM(is_fraud) AS fraud_transactions
FROM transactions
GROUP BY DATE(trans_date_trans_time), category
HAVING SUM(amt) > 2000
ORDER BY daily_spending DESC
LIMIT 10;


SELECT
    DATE(trans_date_trans_time) AS transaction_date,
    card_key,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amt), 2) AS daily_spending,
    SUM(is_fraud) AS fraud_transactions
FROM transactions
GROUP BY DATE(trans_date_trans_time), card_key
HAVING SUM(amt) > 2000
ORDER BY daily_spending DESC
LIMIT 10;


SELECT
    strftime('%Y-%m', trans_date_trans_time) AS transaction_month,
    COUNT(*) AS total_transactions,
    SUM(is_fraud) AS fraud_transactions,
    ROUND(AVG(is_fraud) * 100, 2) AS fraud_rate,
    ROUND(
        SUM(CASE WHEN is_fraud = 1 THEN amt ELSE 0 END), 2
    ) AS total_fraud_amount
FROM transactions
GROUP BY transaction_month
ORDER BY transaction_month;


WITH transaction_groups AS (
    SELECT
        card_key,
        trans_date_trans_time,
        category,
        amt,
        is_fraud,
        SUM(
            CASE
                WHEN time_delta_seconds IS NULL
                     OR time_delta_seconds > 3600
                THEN 1
                ELSE 0
            END
        ) OVER (
            PARTITION BY card_key
            ORDER BY trans_date_trans_time
        ) AS sequence_id
    FROM transactions
),

sequence_analysis AS (
    SELECT
        card_key,
        DATE(MIN(trans_date_trans_time)) AS transaction_date,
        COUNT(*) AS transaction_count,
        COUNT(DISTINCT category) AS unique_categories,
        ROUND(SUM(amt), 2) AS total_amount,
        SUM(is_fraud) AS fraud_transactions
    FROM transaction_groups
    GROUP BY card_key, sequence_id
    HAVING COUNT(DISTINCT category) >= 3
)

SELECT *
FROM sequence_analysis
ORDER BY fraud_transactions DESC, transaction_count DESC
LIMIT 10;
