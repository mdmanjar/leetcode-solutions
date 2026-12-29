# Write your MySQL query statement below
with cte as(
        select
                departmentId,
                name,
                salary,
                dense_rank() over(PARTITION BY departmentId order BY salary desc) as r
        from Employee
        )
select
        d.name as 'Department',
        c.name as 'Employee',
        c.salary as salary
from cte c
join Department d
on c.departmentId=d.id
where r<=3;