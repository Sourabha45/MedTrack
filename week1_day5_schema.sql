CREATE DATABASE medtrack_db;
USE medtrack_db;
CREATE TABLE manufacturers (manufacturer_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, country VARCHAR(100));
CREATE TABLE medicines (medicine_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, category VARCHAR(100), unit_price DECIMAL(10,2) UNSIGNED, stock_quantity INT UNSIGNED, drug_code VARCHAR(100) UNIQUE, manufacturer_id INT, FOREIGN KEY(manufacturer_id) REFERENCES manufacturers(manufacturer_id));
CREATE TABLE patients (patient_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, email VARCHAR(100) UNIQUE, phone VARCHAR(20), reward_points INT NOT NULL DEFAULT 0, registered_date DATETIME DEFAULT CURRENT_TIMESTAMP);
INSERT INTO manufacturers (manufacturer_id,name,country) VALUES (1,'Pfizer Labs','USA'),(2,'Novartis AG','Switzerland'),(3,'Sun Pharma Ltd','India');
INSERT INTO medicines (medicine_id,name,category,unit_price,stock_quantity,drug_code,manufacturer_id) VALUES (1,'Paracetamol 500mg','Analgesics',25.99,50,'PC001',1),(2,'Amoxicillin 250mg','Antibiotics',89.99,30,'AM002',1),(3,'Cetirizine 10mg','Antihistamines',19.99,40,'CT003',2),(4,'Insulin Glargine','Diabetes',120.00,25,'IG004',2),(5,'Atorvastatin 20mg','Cardiac',65.00,35,'AT005',3);
INSERT INTO patients (patient_id,name,email,phone,reward_points) VALUES (1,'Priya Sharma','priya@clinic.com','9990001111',150),(2,'Rahul Mehta','rahul@clinic.com','9990002222',80),(3,'Sneha Patel','sneha@clinic.com','9990003333',220);
