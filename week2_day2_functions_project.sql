USE medtrack_db;
CREATE VIEW medicine_revenue AS SELECT m.medicine_id,m.name,m.manufacturer_id,COALESCE(SUM(pi.quantity),0) AS units_sold,COALESCE(SUM(pi.quantity*pi.unit_price),0) AS revenue FROM medicines m LEFT JOIN prescription_items pi ON pi.medicine_id=m.medicine_id GROUP BY m.medicine_id,m.name,m.manufacturer_id;
CREATE VIEW manufacturer_revenue AS SELECT mf.manufacturer_id,mf.name AS manufacturer_name,COUNT(mr.medicine_id) AS medicine_count,COALESCE(SUM(mr.revenue),0) AS revenue FROM manufacturers mf LEFT JOIN medicine_revenue mr ON mr.manufacturer_id=mf.manufacturer_id GROUP BY mf.manufacturer_id,mf.name;
CREATE VIEW pharmacy_dashboard AS SELECT (SELECT COUNT(*) FROM patients) AS total_patients,(SELECT COUNT(*) FROM prescriptions) AS total_prescriptions,(SELECT COALESCE(SUM(revenue),0) FROM medicine_revenue) AS total_revenue,(SELECT name FROM medicine_revenue ORDER BY revenue DESC,medicine_id ASC LIMIT 1) AS top_medicine;
-- Q1
SELECT medicine_id,UPPER(name) AS upper_name,CHAR_LENGTH(name) AS name_length,CONCAT(name,' (',drug_code,')') AS label FROM medicines ORDER BY medicine_id;
-- Q2
SELECT medicine_id,ROUND(unit_price*1.18,2) AS price_with_tax,FLOOR(unit_price) AS price_floor FROM medicines ORDER BY medicine_id;
-- Q3
SELECT prescription_id,DATE(prescribed_date) AS rx_date,MONTHNAME(prescribed_date) AS rx_month,DATEDIFF(CURDATE(),DATE(prescribed_date)) AS days_ago FROM prescriptions ORDER BY prescription_id;
-- Q4
SELECT pa.patient_id,pa.name,COALESCE(SUM(pr.total_amount),0) AS total_spent FROM patients pa LEFT JOIN prescriptions pr ON pr.patient_id=pa.patient_id GROUP BY pa.patient_id,pa.name ORDER BY pa.patient_id;
