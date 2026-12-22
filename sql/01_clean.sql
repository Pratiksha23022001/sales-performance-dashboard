-- Deduplicate, standardise region names, drop rows with no sales value.
DROP TABLE IF EXISTS sales_clean;
CREATE TABLE sales_clean AS
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_date) AS rn
    FROM sales_raw
)
SELECT order_id,
       order_date,
       UPPER(SUBSTR(TRIM(region), 1, 1)) || LOWER(SUBSTR(TRIM(region), 2)) AS region,
       category, product, quantity, discount, sales, cost,
       ROUND(sales - cost, 2) AS profit
FROM ranked
WHERE rn = 1 AND sales IS NOT NULL;
