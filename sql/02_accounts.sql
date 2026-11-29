-- Run once as the local database administrator.
CREATE USER 'course_demo_v00_strong'@'localhost' IDENTIFIED BY 'strong';
GRANT SELECT ON course_sql_demo_v00.products TO 'course_demo_v00_strong'@'localhost';
GRANT SELECT (user_id, username, email, role) ON course_sql_demo_v00.users TO 'course_demo_v00_strong'@'localhost';
GRANT SELECT (record_id, user_id, title, secret_value) ON course_sql_demo_v00.private_records TO 'course_demo_v00_strong'@'localhost';

GRANT SELECT (password_hash) ON course_sql_demo_v00.users TO 'course_demo_v00_strong'@'localhost';
