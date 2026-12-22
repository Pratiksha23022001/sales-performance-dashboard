# Building the Power BI report

1. **Get data > Text/CSV**: load `data/sales_clean.csv`. Set `order_date` to Date.
2. Create the `Date` table from `measures.dax`, mark it as the date table, and sort `Month` by `Month No`.
3. Relate `Date[Date]` (one) to `sales_clean[order_date]` (many).
4. Add the measures from `measures.dax`. Format the % measures as percentages.
5. **Page 1, Executive summary**: cards (Revenue, Profit, Margin %, YoY %), revenue line by month, bar by region, slicers for Year and Category.
6. **Drill-down**: on a matrix, put `category` then `product` on rows.
7. **Page 2, Region detail**: add `region` to the page's drill-through field; show monthly trend, product table and discount margin.
8. Save as `powerbi/sales_dashboard.pbix` and export screenshots to `images/`.
