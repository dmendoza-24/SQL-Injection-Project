USE course_sql_demo_v00;
START TRANSACTION;
UPDATE users SET username = 'daniel', email = 'daniel@example.test', password_hash = 'pbkdf2_sha256$600000$86e6fd41b7c7a4c19d84a44eee2185ab$6e3cc510a7d85cfe513d20bfba92c4992aaea64bed64bf67a478791e09c36a2e' WHERE username IN ('maya', 'daniel');
UPDATE users SET username = 'dev', email = 'dev@example.test', password_hash = 'pbkdf2_sha256$600000$9ac54092c55a3e1415e1754bd15c04ac$ab2417add794a6c07cfb238ea1d00b00816c342bdcf4e16cc946aa7db3b13053' WHERE username IN ('owen', 'dev');
UPDATE users SET username = 'nikhil', email = 'nikhil@example.test', password_hash = 'pbkdf2_sha256$600000$0809b7b4f8c9242224f0aecc622708c8$0f5d1ee32f1668d7800bad990dfa8dde8c683854fd76567dad08e014b7dbf2cb' WHERE username IN ('riley', 'nikhil');
INSERT INTO users (username, password_hash, email, role)
SELECT 'everett', 'pbkdf2_sha256$600000$64bf089624255cf4d060b64bbe5412bf$52600388ed63f6684b9ac423dfb8f995f6cf0830085a66f998b392d1f9cf218c', 'everett@example.test', 'user'
WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = 'everett');
COMMIT;
GRANT SELECT (password_hash) ON course_sql_demo_v00.users TO 'course_demo_v00_strong'@'localhost';

-- The scripted walkthrough no longer connects through the legacy account.
ALTER USER IF EXISTS 'course_demo_v00_weak'@'localhost' ACCOUNT LOCK;
