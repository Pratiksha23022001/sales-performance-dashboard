-- name: yearly_kpis
SELECT SUBSTR(order_date,1,4) AS year, COUNT(*) AS orders,
       ROUND(SUM(sales)) AS revenue, ROUND(SUM(profit)) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales_clean GROUP BY year ORDER BY year;

-- name: monthly_trend
WITH m AS (
    SELECT SUBSTR(order_date,1,7) AS month, SUM(sales) AS revenue, SUM(profit) AS profit
    FROM sales_clean GROUP BY month
)
SELECT month, ROUND(revenue) AS revenue, ROUND(profit) AS profit,
       ROUND(100.0*(revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM m ORDER BY month;

-- name: regional_sales
SELECT region, ROUND(SUM(sales)) AS revenue, ROUND(SUM(profit)) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct,
       RANK() OVER (ORDER BY SUM(sales) DESC) AS revenue_rank
FROM sales_clean GROUP BY region ORDER BY revenue_rank;

-- name: discount_impact
SELECT discount, COUNT(*) AS orders, ROUND(SUM(sales)) AS revenue,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS margin_pct
FROM sales_clean GROUP BY discount ORDER BY discount;
