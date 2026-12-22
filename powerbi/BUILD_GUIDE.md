# Power BI build guide — Sample Superstore

1. Run \`python src/run_pipeline.py\` after placing the Kaggle CSV in \`data/\`.
2. In Power BI Desktop choose **Get data → Text/CSV** and load \`data/superstore_clean.csv\`.
3. Set \`order_date\` and \`ship_date\` to Date; sales/profit/discount to Decimal; quantity to Whole number; IDs and postal code to Text.
4. Create measures from \`powerbi/measures.dax\`.
5. Create the Date table in the DAX file, mark it as the Date table, relate Date[Date] to superstore_clean[order_date], and sort Month by Month Number.

## Suggested pages
- Executive Overview: KPI cards for Sales, Profit, Margin, Orders and Customers; monthly trend; category and region visuals.
- Product Performance: category/subcategory sales and profit; product matrix; top and bottom products.
- Regional Performance: region and state sales/profit comparisons.
- Customer & Discount Analysis: segment contribution; discount bands versus profit margin; loss-making order lines.

Add slicers for Year, Region, Category, Segment and Ship Mode. Test interactions and format currency/percentages consistently.

Save the finished report as \`powerbi/sales_performance_dashboard.pbix\` and add genuine screenshots to \`images/\`. This repository currently contains the build guide and measures, not a completed PBIX.
