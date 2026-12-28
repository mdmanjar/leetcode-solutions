# Write your MySQL query statement below
with cte as(
    select max(salary) as max_salary
    from Employee
)
select 
     max(salary) as SecondHighestSalary
from Employee
where salary<(select max(max_salary) from cte)