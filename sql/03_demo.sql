USE course_sql_demo_v00;
-- Run as the strong database account. Product 1 should be Notebook.
PREPARE lookup FROM 'SELECT name, price, description FROM products WHERE product_id = ?';
SET @product_id = 1;
EXECUTE lookup USING @product_id;
DEALLOCATE PREPARE lookup;
