# Write your MySQL query statement below

WITH DailyTotals AS (
    SELECT
        visited_on,
        SUM(amount) AS daily_amount
    FROM Customer
    GROUP BY visited_on
)
SELECT
    d1.visited_on,
    SUM(d2.daily_amount) AS amount,
    ROUND(SUM(d2.daily_amount) / 7, 2) AS average_amount
FROM DailyTotals d1
JOIN DailyTotals d2
    ON DATEDIFF(d1.visited_on, d2.visited_on) BETWEEN 0 AND 6
WHERE d1.visited_on >= (
    SELECT DATE_ADD(MIN(visited_on), INTERVAL 6 DAY)
    FROM DailyTotals
)
GROUP BY d1.visited_on
ORDER BY d1.visited_on;


