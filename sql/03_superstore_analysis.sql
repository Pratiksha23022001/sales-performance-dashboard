-- Sample Superstore analysis. Run after src/run_pipeline.py.
-- SQLite table: superstore_clean. Each row is an order line.

-- 1. Executive KPIs
SELECT ROUND(SUM(sales),2) total_sales, ROUND(SUM(profit),2) total_profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) profit_margin_pct,
 COUNT(DISTINCT order_id) distinct_orders, COUNT(DISTINCT customer_id) distinct_customers,
 SUM(quantity) units_sold
FROM superstore_clean;

-- 2. Annual trend
SELECT strftime('%Y',order_date) order_year, ROUND(SUM(sales),2) sales,
 ROUND(SUM(profit),2) profit
FROM superstore_clean GROUP BY order_year ORDER BY order_year;

-- 3. Category and subcategory
SELECT category, sub_category, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct
FROM superstore_clean GROUP BY category,sub_category ORDER BY profit DESC;

-- 4. Regional performance
SELECT region, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit
FROM superstore_clean GROUP BY region ORDER BY sales DESC;

-- 5. Customer segment
SELECT segment, COUNT(DISTINCT customer_id) customers, COUNT(DISTINCT order_id) orders,
 ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit
FROM superstore_clean GROUP BY segment ORDER BY sales DESC;

-- 6. Top 10 products by sales
SELECT product_id,product_name,category,sub_category,ROUND(SUM(sales),2) sales,
 ROUND(SUM(profit),2) profit
FROM superstore_clean GROUP BY product_id,product_name,category,sub_category
ORDER BY sales DESC LIMIT 10;

-- 7. Products with negative aggregate profit
SELECT product_id,product_name,category,sub_category,ROUND(SUM(sales),2) sales,
 ROUND(SUM(profit),2) profit
FROM superstore_clean GROUP BY product_id,product_name,category,sub_category
HAVING SUM(profit)<0 ORDER BY profit;

-- 8. Discount bands (association, not causation)
SELECT CASE WHEN discount=0 THEN '0%' WHEN discount<=0.10 THEN '>0-10%'
 WHEN discount<=0.20 THEN '>10-20%' WHEN discount<=0.30 THEN '>20-30%' ELSE '>30%' END discount_band,
 COUNT(*) order_lines,ROUND(SUM(sales),2) sales,ROUND(SUM(profit),2) profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct
FROM superstore_clean GROUP BY discount_band ORDER BY MIN(discount);

-- 9. Shipping mode
SELECT ship_mode,COUNT(DISTINCT order_id) orders,ROUND(SUM(sales),2) sales,
 ROUND(SUM(profit),2) profit,
 ROUND(AVG(julianday(ship_date)-julianday(order_date)),2) avg_ship_days
FROM superstore_clean GROUP BY ship_mode ORDER BY orders DESC;

-- 10. Window function: rank products by profit within category
WITH p AS (
 SELECT category,product_id,product_name,SUM(profit) total_profit
 FROM superstore_clean GROUP BY category,product_id,product_name
)
SELECT category,product_id,product_name,ROUND(total_profit,2) total_profit,
 RANK() OVER(PARTITION BY category ORDER BY total_profit DESC) category_profit_rank
FROM p ORDER BY category,category_profit_rank;
