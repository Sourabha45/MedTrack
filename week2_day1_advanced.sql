USE medtrack_db;
CREATE TABLE prescriptions (prescription_id INT AUTO_INCREMENT PRIMARY KEY,patient_id INT NOT NULL,total_amount DECIMAL(10,2),prescribed_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,status ENUM('Pending','Dispensed','Delivered','Cancelled'),payment_status ENUM('Paid','Unpaid','Partial'),FOREIGN KEY(patient_id) REFERENCES patients(patient_id) ON DELETE RESTRICT);
CREATE TABLE prescription_items (prescription_item_id INT AUTO_INCREMENT PRIMARY KEY,prescription_id INT NOT NULL,medicine_id INT NOT NULL,quantity INT UNSIGNED NOT NULL,unit_price DECIMAL(10,2) NOT NULL,FOREIGN KEY(prescription_id) REFERENCES prescriptions(prescription_id),FOREIGN KEY(medicine_id) REFERENCES medicines(medicine_id));
INSERT INTO prescriptions (prescription_id,patient_id,total_amount,status,payment_status) VALUES (1,1,141.97,'Dispensed','Paid'),(2,2,19.99,'Delivered','Paid'),(3,3,120.00,'Pending','Unpaid');
INSERT INTO prescription_items (prescription_item_id,prescription_id,medicine_id,quantity,unit_price) VALUES (1,1,1,2,25.99),(2,1,2,1,89.99),(3,2,3,1,19.99),(4,3,4,1,120.00);
CREATE VIEW low_stock_medicines AS SELECT medicine_id,name,category,stock_quantity FROM medicines WHERE stock_quantity < 20;
CREATE VIEW daily_dispensing AS SELECT DATE(prescribed_date) AS dispense_date,COUNT(prescription_id) AS prescriptions_count,SUM(total_amount) AS revenue FROM prescriptions GROUP BY DATE(prescribed_date);
CREATE VIEW medicine_dispensing_summary AS SELECT m.medicine_id,m.name,COALESCE(SUM(pi.quantity),0) AS total_units_dispensed,COALESCE(SUM(pi.quantity*pi.unit_price),0) AS total_revenue FROM medicines m LEFT JOIN prescription_items pi ON pi.medicine_id=m.medicine_id GROUP BY m.medicine_id,m.name;
-- Q1
SELECT pr.prescription_id,pa.name AS patient_name,pr.total_amount FROM prescriptions pr INNER JOIN patients pa ON pa.patient_id=pr.patient_id ORDER BY pr.prescription_id;
-- Q2
SELECT m.medicine_id,m.name FROM medicines m LEFT JOIN prescription_items pi ON pi.medicine_id=m.medicine_id WHERE pi.prescription_item_id IS NULL ORDER BY m.medicine_id;
-- Q3
SELECT pa.patient_id,pa.name,COUNT(pr.prescription_id) AS prescription_count FROM prescriptions pr RIGHT JOIN patients pa ON pa.patient_id=pr.patient_id GROUP BY pa.patient_id,pa.name ORDER BY pa.patient_id;
-- Q4
SELECT m.medicine_id,m.name,pi.prescription_item_id FROM medicines m LEFT JOIN prescription_items pi ON pi.medicine_id=m.medicine_id UNION SELECT m.medicine_id,m.name,pi.prescription_item_id FROM medicines m RIGHT JOIN prescription_items pi ON pi.medicine_id=m.medicine_id ORDER BY medicine_id,prescription_item_id;
-- Q5
SELECT patient_id,name FROM patients WHERE patient_id IN (SELECT patient_id FROM prescriptions WHERE status='Pending') ORDER BY patient_id;
-- Q6
SELECT prescription_id,total_amount,CASE WHEN total_amount >= 100 THEN 'Large' WHEN total_amount >= 50 THEN 'Medium' ELSE 'Small' END AS size_band FROM prescriptions ORDER BY prescription_id;
-- Q7
SET @reorder_level = 20;
SELECT medicine_id,name,stock_quantity FROM medicines WHERE stock_quantity < @reorder_level ORDER BY medicine_id;
-- Q8
START TRANSACTION;
UPDATE medicines SET stock_quantity=stock_quantity-1 WHERE medicine_id=1;
ROLLBACK;
SELECT stock_quantity FROM medicines WHERE medicine_id=1;
