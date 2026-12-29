# Write your MySQL query statement below
with cte as(select name,salary, dense_rank() over(partition by departmentId order by salary desc) as 'r',departmentId from Employee) 
     select d.name as 'Department',c.name as 'Employee',c.salary as salary from cte c join Department d on c.departmentId=d.id where r in (1,2,3);