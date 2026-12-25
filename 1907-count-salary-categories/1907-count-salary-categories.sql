# Write your MySQL query statement below
WITH low AS (
    SELECT COUNT(*) AS cnt FROM Accounts WHERE income < 20000
),
medium AS (
    SELECT COUNT(*) AS cnt FROM Accounts WHERE income BETWEEN 20000 AND 50000
),
high AS (
    SELECT COUNT(*) AS cnt FROM Accounts WHERE income > 50000
)
SELECT 'Low Salary' AS category, cnt AS accounts_count FROM low
UNION ALL
SELECT 'Average Salary' AS category, cnt AS accounts_count FROM medium
UNION ALL
SELECT 'High Salary' AS category, cnt AS accounts_count FROM high;