CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  RETURN (
      WITH cte AS (
          SELECT
              salary,
              DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
          FROM Employee
      )
      SELECT DISTINCT salary
      FROM cte
      WHERE salary_rank = N
  );
END