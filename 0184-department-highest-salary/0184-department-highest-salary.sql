WITH cte AS (
    SELECT
        e.departmentId AS dept_id,
        MAX(e.salary) AS max_salary
    FROM Employee e
    GROUP BY e.departmentId
)
SELECT
    d.name AS Department,
    e.name AS Employee,
    e.salary AS Salary
FROM cte c
JOIN Employee e
    ON e.departmentId = c.dept_id
   AND e.salary = c.max_salary
JOIN Department d
    ON e.departmentId = d.id;
     
