WITH DistinctExamDates AS (
    SELECT DISTINCT
        student_id,
        subject,
        exam_date,
        score
    FROM Scores
),
RankedScores AS (
    SELECT DISTINCT
        student_id,
        subject,
        FIRST_VALUE(score) OVER (
            PARTITION BY student_id, subject
            ORDER BY exam_date ASC
        ) AS first_score,
        LAST_VALUE(score) OVER (
            PARTITION BY student_id, subject
            ORDER BY exam_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
        ) AS latest_score,
        COUNT(*) OVER (
            PARTITION BY student_id, subject
        ) AS distinct_exam_dates
    FROM DistinctExamDates
)
SELECT
    student_id,
    subject,
    first_score,
    latest_score
FROM RankedScores
WHERE distinct_exam_dates >= 2
  AND latest_score > first_score
ORDER BY student_id ASC, subject ASC;