/* Write your T-SQL query statement below */
with cte as(
    select 
          customer_number as cn,
          count(customer_number) as count
    from Orders
    group by customer_number
)
select
     cn as customer_number
from cte
where count=(select max(count) from cte)