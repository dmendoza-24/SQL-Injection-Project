-- Run once in Workbench as the local database administrator.
CREATE DATABASE course_sql_demo_v00 CHARACTER SET utf8mb4;
USE course_sql_demo_v00;
CREATE TABLE users (
  user_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(64) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  email VARCHAR(254) NOT NULL UNIQUE,
  role VARCHAR(20) NOT NULL
);
CREATE TABLE products (
  product_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  description VARCHAR(500) NOT NULL,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
);
CREATE TABLE private_records (
  record_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  user_id INT UNSIGNED NOT NULL,
  title VARCHAR(100) NOT NULL,
  secret_value VARCHAR(255) NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users(user_id)
);
START TRANSACTION;
INSERT INTO users (user_id, username, password_hash, email, role) VALUES
(1, 'daniel', 'pbkdf2_sha256$600000$86e6fd41b7c7a4c19d84a44eee2185ab$6e3cc510a7d85cfe513d20bfba92c4992aaea64bed64bf67a478791e09c36a2e', 'daniel@example.test', 'user'),
(2, 'dev', 'pbkdf2_sha256$600000$9ac54092c55a3e1415e1754bd15c04ac$ab2417add794a6c07cfb238ea1d00b00816c342bdcf4e16cc946aa7db3b13053', 'dev@example.test', 'user'),
(3, 'nikhil', 'pbkdf2_sha256$600000$0809b7b4f8c9242224f0aecc622708c8$0f5d1ee32f1668d7800bad990dfa8dde8c683854fd76567dad08e014b7dbf2cb', 'nikhil@example.test', 'admin'),
(4, 'everett', 'pbkdf2_sha256$600000$64bf089624255cf4d060b64bbe5412bf$52600388ed63f6684b9ac423dfb8f995f6cf0830085a66f998b392d1f9cf218c', 'everett@example.test', 'user');
INSERT INTO products (product_id, name, description, price) VALUES
(1,'Notebook','Grid paper',4.50),(2,'Desk lamp','Adjustable lamp',18.95),(3,'Pen','Blue ink',1.25);
INSERT INTO private_records (record_id,user_id,title,secret_value) VALUES
(1,1,'Locker note','DEMO-V00-LOCKER'),(2,2,'Pickup code','DEMO-PICKUP-BRAVO');
COMMIT;
