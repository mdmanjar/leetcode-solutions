# Write your MySQL query statement below
WITH temp1 AS (
    SELECT product_id, store1
    FROM Products
    WHERE store1 IS NOT NULL
),
temp2 AS (
    SELECT product_id, store2
    FROM Products
    WHERE store2 IS NOT NULL
),
temp3 AS (
    SELECT product_id, store3
    FROM Products
    WHERE store3 IS NOT NULL
)
SELECT product_id, 'store1' AS store, store1 AS price
FROM temp1
UNION ALL
SELECT product_id, 'store2' AS store, store2 AS price
FROM temp2
UNION ALL
SELECT product_id, 'store3' AS store, store3 AS price
FROM temp3;



