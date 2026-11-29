# Write your MySQL query statement below
WITH ProcessDuration AS (
    SELECT
        machine_id,
        process_id,
        SUM(CASE WHEN activity_type = 'end' THEN timestamp ELSE -timestamp END) AS duration
    FROM Activity
    GROUP BY machine_id, process_id
)
SELECT
    machine_id,
    ROUND(AVG(duration), 3) AS processing_time
FROM ProcessDuration
GROUP BY machine_id;
