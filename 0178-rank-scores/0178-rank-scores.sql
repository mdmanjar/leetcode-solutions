# Write your MySQL query statement below
-- with cte as(
--     select 
--          score,
--          dense_rank() over(order by score desc) as 'rank'
--     from Scores
-- )
-- select
--      score,
--      `rank`
-- from cte
-- order by score desc;

    select 
         score,
         dense_rank() over(order by score desc) as 'rank'
    from Scores
    order by score desc;