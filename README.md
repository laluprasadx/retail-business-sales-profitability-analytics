
# Retail Business Sales & Profitability Analytics

## Project Overview

This project analyses a simulated retail business dataset to understand sales performance, profitability, regional performance, customer segments, product performance and the impact of discounts.

The project uses Python, SQL, PostgreSQL and Power BI to transform raw retail data into meaningful business insights and interactive visualisations.

## Business Objectives

- Evaluate overall sales and profitability.
- Identify the strongest and weakest performing regions.
- Analyse product and sub-category profitability.
- Understand customer segment performance.
- Investigate the relationship between discounts and profit.
- Identify business opportunities and areas requiring improvement.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and exploratory analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualisation |
| Jupyter Notebook | Exploratory Data Analysis |
| PostgreSQL | Data storage |
| SQL | Business analysis and querying |
| Power BI | Interactive dashboards |
| Git & GitHub | Version control and project hosting |

## Dataset

**Dataset:** Sample Superstore

The dataset contains simulated retail transactions, including:

- Order and shipping dates
- Customer information
- Product categories and sub-categories
- Sales and quantity
- Discounts
- Profit
- Regional information

**Dataset size:** 9,994 records and 21 original columns.

## Project Structure

```text
Retail-Business-Analytics/
│
├── data/
│   ├── raw/
│   │   └── SampleSuperstore.csv
│   └── processed/
│       └── superstore_cleaned.csv
│
├── notebooks/
│   └── 01_exploratory_data_analysis.ipynb
│
├── python/
│   ├── test_environment.py
│   ├── inspect_dataset.py
│   ├── data_quality.py
│   ├── clean_data.py
│   ├── validate_clean_data.py
│   └── load_postgres.py
│
├── sql/
│   ├── 01_business_overview.sql
│   ├── 02_regional_analysis.sql
│   ├── 03_product_analysis.sql
│   ├── 04_customer_segment_analysis.sql
│   ├── 05_monthly_sales_trend.sql
│   ├── 06_top_bottom_products.sql
│   └── 07_discount_analysis.sql
│
├── powerbi/
│   └── Retail_Business_Sales_Profitability.pbix
│
├── reports/
│   └── business_insights.md
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Cleaning and Preparation

Python was used to:

- Inspect the original dataset.
- Check for missing values and duplicate records.
- Convert order and shipping dates into datetime format.
- Convert postal codes into text.
- Calculate delivery days.
- Calculate row-level profit margins.
- Export the cleaned dataset.

The cleaned dataset contains 9,994 rows and 23 columns.

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Records | 9,994 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Overall Profit Margin | 12.47% |

## SQL Analysis

PostgreSQL was used to perform business analysis through seven SQL scripts:

1. Business Overview
2. Regional Analysis
3. Product Analysis
4. Customer Segment Analysis
5. Monthly Sales Trends
6. Top and Bottom Performing Products
7. Discount Analysis

## Power BI Dashboard

The interactive Power BI report contains three pages:

### 1. Executive Overview
- Total Sales
- Total Profit
- Overall Profit Margin
- Total Orders
- Monthly Sales Trend
- Sales vs Profit by Category
- Profit by Region

### 2. Product Performance
- Profit by Sub-Category
- Sales by Sub-Category
- Top 10 Products by Profit
- Bottom 10 Products by Profit

### 3. Regional & Customer Analysis
- Sales by Region
- Profit by Region
- Sales by Customer Segment
- Profit by Customer Segment

Interactive slicers allow users to filter the report by region, year and category across all three pages.

## Regional Performance: Initial Findings

- West recorded the highest sales at $725,457.82.
- West generated the highest profit at $108,418.45.
- West achieved a 14.94% profit margin.
- Central recorded the lowest regional profit margin at 7.92%.
- South recorded the lowest sales at $391,721.91.

Further findings and recommendations are documented in `reports/business_insights.md`.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Retail-Business-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Python scripts

Run the data inspection, cleaning and validation scripts from the project root.

```bash
python python/inspect_dataset.py
python python/data_quality.py
python python/clean_data.py
python python/validate_clean_data.py
```

### 5. Set up PostgreSQL

Create a PostgreSQL database named:

```text
retail_analytics
```

Load the cleaned CSV into the database using the Python loading script. Then execute the SQL scripts in the `sql/` directory.

### 6. Explore the Power BI report

Open:

```text
powerbi/Retail_Business_Sales_Profitability.pbix
```

## Business Insights and Recommendations

See:

`reports/business_insights.md`

## Project Status

Core Python data preparation, exploratory analysis, PostgreSQL analysis and the three-page Power BI dashboard have been completed.

Business documentation and GitHub publication are being finalised.

## Disclaimer

This project uses a simulated retail dataset for educational and portfolio purposes. It does not represent actual company financial or customer data.

## Dashboard Screenshots

### 1. Executive Overview

![Executive Overview](images/Executive%20Overview%20Dashboard.png)

### 2. Product Performance

![Product Performance](images/Product%20Performance%20Dashboard.png)

### 3. Regional & Customer Analysis

![Regional and Customer Analysis](images/Regional%20&%20Customer%20Analysis%20Dashboard.png)