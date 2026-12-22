# Sales Performance Analysis & Business Intelligence

A portfolio project using the Sample - Superstore dataset to analyze sales, profitability, product performance, customers, and regional results.

## Dataset at a glance
- **Rows:** 9,994
- **Columns:** 21
- **Order date range:** 2014-01-03 to 2017-12-30
- **Distinct orders:** 5,009
- **Distinct customers:** 793
- **Distinct products:** 1,862
- **Total sales:** $2,297,200.86
- **Total profit:** $286,397.02
- **Average row-level discount:** 15.62%

## Business questions
1. How are sales and profit trending over time?
2. Which product categories and subcategories contribute most to sales and profit?
3. Which regions perform best, and where are losses concentrated?
4. How do customer segments contribute to sales and profitability?
5. How are discounts associated with profit and loss?
6. Which products generate the highest sales and profit, and which generate losses?

## Project structure
```text
sales-performance-analysis/
├── data/
│   ├── raw/Sample - Superstore.csv
│   └── processed/superstore_clean.csv
├── sql/
│   └── analysis_queries.sql
├── python/
│   └── exploratory_analysis.py
├── power_bi/
│   └── dax_measures.md
├── docs/
│   └── data_dictionary.md
├── requirements.txt
└── README.md
```

## How to run
### Python
```bash
pip install -r requirements.txt
python python/exploratory_analysis.py
```

### SQL
Import `data/processed/superstore_clean.csv` into a table named `superstore` using your SQL tool, then run `sql/analysis_queries.sql`. The queries use broadly supported SQL syntax; date functions may need small adjustments for your database.

### Power BI
1. Open Power BI Desktop.
2. Select **Get data → Text/CSV**.
3. Load `data/processed/superstore_clean.csv`.
4. Set `order_date` and `ship_date` to Date; sales, profit, discount and quantity to numeric types.
5. Create the measures in `power_bi/dax_measures.md`.
6. Build the report pages suggested below.

## Suggested Power BI report pages
- **Executive overview:** Sales, Profit, Profit Margin, Orders, Quantity; monthly sales/profit trend.
- **Product performance:** Sales and profit by category/subcategory; top and bottom products.
- **Regional performance:** Sales and profit by region/state; map or bar chart.
- **Customer analysis:** Sales and profit by segment; top customers.
- **Discount analysis:** Discount band versus sales and profit; loss-making order lines.

## Verified observations from this dataset
- Technology has the highest category sales ($836,154.03) and profit ($145,454.95).
- Furniture generated $741,999.80 in sales but only $18,451.27 in profit.
- The West region has the highest sales ($725,457.82) and profit ($108,418.45).
- 2017 has the highest annual sales in the supplied data ($733,215.26).
- 1,871 transaction rows have negative profit; investigate discounting and product mix rather than assuming all sales are profitable.
- No missing values were detected in the 21 supplied columns.

These are descriptive findings, not causal conclusions. In particular, discount/profit relationships should be explored before making pricing recommendations.

## Data quality notes
- The original CSV is retained unchanged under `data/raw/`.
- The processed copy standardizes column names and converts dates to ISO format.
- The source contains 9,994 rows and no null values in the supplied columns.
- `Row ID` is a row identifier, not a business transaction key. Use distinct `Order ID` for order counts.
- Profit can be negative; do not remove loss-making rows.
- The data represents United States Superstore transactions and covers 2014–2017.

## Limitations
This repository contains the dataset, reproducible Python analysis, SQL queries, and Power BI build instructions/measures. A `.pbix` dashboard file is not included; create and save it in Power BI Desktop after loading the processed CSV.

## Portfolio description
Analyzed 9,994 retail transaction records using Python and SQL to evaluate sales trends, profitability, product categories, customer segments, regional performance, and discount patterns. Prepared a cleaned dataset and Power BI dashboard specification with business-focused KPIs and analysis questions.
