with buy as( select       stock_name,       operation,       sum(price) as total from Stocks group by stock_name,operation) 
SELECT 
    stock_name,
    SUM(CASE WHEN operation = 'Buy' THEN -total ELSE total END) AS capital_gain_loss
FROM buy
GROUP BY stock_name;

