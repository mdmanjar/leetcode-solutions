# Write your MySQL query statement below
with cte as(
    select
          *,
          id-row_number() over(order by id) as grp
    from Stadium
    where people>=100
    order by visit_date asc
)
select
     id,
     visit_date,
     people
from cte
where grp in 
(select grp from cte group by grp having count(*)>2)