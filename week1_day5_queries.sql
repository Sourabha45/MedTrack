USE medtrack_db;
-- Q1
SELECT name,stock_quantity FROM medicines WHERE stock_quantity > 30 ORDER BY name ASC;
-- Q2
SELECT name,unit_price FROM medicines ORDER BY unit_price DESC,name ASC;
-- Q3
SELECT category,COUNT(*) AS medicine_count,SUM(stock_quantity) AS total_stock FROM medicines GROUP BY category ORDER BY category;
-- Q4
SELECT manufacturer_id,COUNT(*) AS medicine_count,AVG(unit_price) AS avg_price FROM medicines GROUP BY manufacturer_id HAVING COUNT(*) >= 2 ORDER BY manufacturer_id;
-- Q5
SELECT COUNT(*) AS total_medicines,MIN(unit_price) AS min_price,MAX(unit_price) AS max_price,AVG(unit_price) AS avg_price FROM medicines;
