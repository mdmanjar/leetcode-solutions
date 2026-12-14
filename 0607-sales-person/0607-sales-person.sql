# Write your MySQL query statement below
# Write your MySQL query statement below
SELECT name FROM SalesPerson WHERE sales_id NOT IN (SELECT sales_id FROM Orders INNER JOIN Company USING(com_id) WHERE name = "RED")
