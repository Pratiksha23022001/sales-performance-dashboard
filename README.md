# Superstore Sales Performance Analysis

An end-to-end retail analytics portfolio project using the public educational Sample - Superstore dataset. It demonstrates data validation and cleaning with Python/Pandas, SQL business analysis with SQLite, and Power BI dashboard design.

> **Dataset transparency:** This is a public sample/educational dataset, not proprietary company data and not evidence of employment with the retailer. Dataset source: [Kaggle — Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). It represents sample US retail transactions from 2014–2017.

## Business objective
Analyze order-line transactions to understand revenue, profit, product performance, customer segments, regional performance, shipping patterns and the relationship between discounts and profitability.

## Dataset
- Source: [Kaggle — Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- File expected locally: \`data/Sample - Superstore.csv\`
- Shape: 9,994 rows × 21 columns
- Order date range: 2014-01-03 to 2017-12-30
- Grain: one row represents a product line on an order; an order can contain multiple rows.
- Fields include order/ship dates, customer and segment, geography, product hierarchy, sales, quantity, discount and profit.

### Dataset setup
Download the CSV from the Kaggle source above and place it in \`data/\` without renaming it. The raw CSV is intentionally not committed to this repository; see [data/DATASET_INSTRUCTIONS.md](data/DATASET_INSTRUCTIONS.md).

## Tools
- Python and Pandas — data loading, validation, cleaning and EDA
- SQLite and SQL — KPI, category, region, segment, product and discount analysis
- Power BI and DAX — interactive KPI and reporting layer
- Git/GitHub — version control and documentation

## Run the Python pipeline
Python 3.10+ recommended.

\`\`\`bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/run_pipeline.py
\`\`\`

The script expects \`data/Sample - Superstore.csv\` and generates:
- \`data/superstore_clean.csv\`
- \`data/superstore_analysis.db\` (SQLite database, table: \`superstore_clean\`)
- \`data/superstore_kpi_summary.csv\`
- Category, region, segment, monthly and discount analysis CSVs
- \`images/preview.png\`

## SQL analysis
After running the Python pipeline, open \`data/superstore_analysis.db\` with DB Browser for SQLite or another SQLite client and run [sql/03_superstore_analysis.sql](sql/03_superstore_analysis.sql). It covers executive KPIs, annual trends, category/subcategory performance, regional and segment analysis, top products, loss-making products, discount bands, shipping modes and product ranking with a window function.

## Power BI
Follow [powerbi/BUILD_GUIDE.md](powerbi/BUILD_GUIDE.md) and use \`data/superstore_clean.csv\`. DAX measures are in [powerbi/measures.dax](powerbi/measures.dax). Suggested report pages: Executive Overview, Product Performance, Regional Performance, Customer & Discount Analysis.

A completed \`.pbix\` has not yet been created. Save it from Power BI Desktop as \`powerbi/sales_performance_dashboard.pbix\` and add actual dashboard screenshots to \`images/\` only after building the report.

## Verified source-data checks
The supplied CSV was inspected locally:
- 9,994 rows and 21 columns
- 0 missing values across supplied columns
- 0 exact duplicate rows
- 5,009 distinct orders; 793 distinct customers; 1,862 distinct products
- Total sales: **$2,297,200.86**
- Total profit: **$286,397.02**
- Profit margin: **12.47%**
- 1,871 order-line rows have negative profit

### Category performance

| Category | Sales | Profit |
|---|---:|---:|
| Technology | $836,154.03 | $145,454.95 |
| Furniture | $741,999.80 | $18,451.27 |
| Office Supplies | $719,047.03 | $122,490.80 |

### Regional performance

| Region | Sales | Profit |
|---|---:|---:|
| West | $725,457.82 | $108,418.45 |
| East | $678,781.24 | $91,522.78 |
| Central | $501,239.89 | $39,706.36 |
| South | $391,721.90 | $46,749.43 |

These are descriptive observations, not causal conclusions. For example, a relationship between discount and profit does not prove that discounting caused a loss.

## Data quality and analytical cautions
- \`row_id\` identifies an order line, not a distinct order. Use distinct \`order_id\` for order counts.
- One order may have multiple product rows. Do not deduplicate on Order ID.
- Negative profit is valid information; retain it for analysis.
- Postal codes are identifiers and should be treated as text.
- Overall profit margin is total profit divided by total sales, not an unweighted average of row-level margins.
- Discount/profit analysis is observational; avoid causal claims.

## Portfolio summary
Analyzed 9,994 Sample Superstore order lines using Python/Pandas and SQL to evaluate sales trends, profitability, product categories, customer segments, regional performance and discount patterns. Prepared Power BI DAX measures and a dashboard specification to communicate business KPIs and insights.

## Status
- [x] Dataset source and setup documented
- [x] Python pipeline prepared for the Superstore schema
- [x] SQL analysis queries prepared
- [x] Power BI measures and build guide prepared
- [x] Run the pipeline against the supplied CSV and validate generated outputs (9,994 rows loaded into SQLite)
- [ ] Build and save the Power BI PBIX
- [ ] Add genuine dashboard screenshots
