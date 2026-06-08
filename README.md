# Sales Analytics Data Pipeline + Power BI Dashboard

## Project Overview

This project analyzes sales order data to understand total sales, order volume, customer count, product count, regional performance, product category performance, customer segments, shipping modes, and sales trends over time.

I built this project to practice a complete data analytics workflow from raw sales data to cleaned data and then to a Power BI dashboard. The project uses Python for data cleaning, SQL for analysis logic, and Power BI for dashboard reporting.

## Business Problem

Sales data can become difficult to understand when it is stored as raw transaction records. This project answers the business question:

**Which regions, product categories, customer segments, and shipping modes are driving sales performance?**

The dashboard helps users quickly understand overall sales performance and identify important patterns across time, region, category, segment, and shipping mode.

## Dashboard Screenshot

![Sales Analytics Data Pipeline Dashboard](dashboard_screenshot.png)

## Dashboard KPIs

| Metric          | Value |
| --------------- | ----: |
| Total Sales     | 2.26M |
| Total Orders    | 4,922 |
| Total Customers |   793 |
| Total Products  | 1,861 |

## Tools Used

* Python
* pandas
* SQL
* Power BI
* CSV
* GitHub

## Project Workflow

1. Loaded the raw sales dataset from CSV.
2. Cleaned and standardized column names using Python.
3. Converted date columns into proper date format.
4. Created new columns such as order year, order month, order month-year, order quarter, order weekday, shipping days, and sales band.
5. Exported a cleaned analysis-ready dataset.
6. Wrote SQL queries to validate and analyze sales performance.
7. Built a Power BI dashboard with KPI cards, charts, and slicers.
8. Used the dashboard to identify business insights and recommendations.

## Dashboard Visuals

The Power BI dashboard includes:

* Total Sales KPI
* Total Orders KPI
* Total Customers KPI
* Total Products KPI
* Sales Trend Over Time
* Sales by Category
* Sales by Region
* Sales by Ship Mode
* Sales by Customer Segment
* Region slicer
* Category slicer
* Order Year slicer

## Key Insights

1. Total sales are around 2.26M.
2. The dataset contains around 4,922 unique orders.
3. The West and East regions show stronger sales compared with other regions.
4. Technology is the highest performing product category by sales.
5. Standard Class contributes the highest sales among shipping modes.
6. Consumer customers contribute the highest sales among customer segments.
7. Sales show movement across time with visible fluctuations.

## Business Recommendations

1. Focus on maintaining sales performance in strong regions such as West and East.
2. Review lower-performing regions to understand if sales can be improved through marketing or product availability.
3. Track Technology products closely because they contribute strongly to total sales.
4. Use customer segment analysis to support targeted sales and marketing decisions.
5. Review shipping mode performance to understand customer delivery preferences.
6. Monitor monthly sales trends to identify seasonal changes and business opportunities.

## Project Files

| File                        | Description                                                   |
| --------------------------- | ------------------------------------------------------------- |
| `README.md`                 | Project summary, workflow, insights, and dashboard screenshot |
| `data_cleaning_script.py`   | Python script used to clean and prepare the sales dataset     |
| `create_tables.sql`         | SQL table creation script                                     |
| `data_analysis_queries.sql` | SQL queries used for sales analysis                           |
| `data_dictionary.md`        | Explanation of important dataset columns                      |
| `power_bi_dax_measures.txt` | Power BI DAX measures used for dashboard calculations         |
| `insights.md`               | Detailed insights and business recommendations                |
| `dashboard_screenshot.png`  | Final Power BI dashboard screenshot                           |
| `requirements.txt`          | Python package requirements                                   |

## How to Run the Python Script

1. Install the required package:

```bash
pip install -r requirements.txt
```

2. Place the raw sales CSV file in the same folder as the script or update the file path in the script.

3. Run the script:

```bash
python data_cleaning_script.py
```

4. Use the cleaned output file in Power BI to build the dashboard.

## Resume Bullet

Analyzed 9K+ sales transaction records using Python, SQL, and Power BI to build a sales analytics dashboard tracking total sales, order volume, customer count, product count, sales trends, regional performance, category performance, shipping mode, and customer segment insights.
