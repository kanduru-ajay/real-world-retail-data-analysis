
# Real-World Retail Sales and Profitability Analysis

## Project Overview

This project focuses on analyzing real-world retail
transaction data using Python.

The objective is to understand business performance,
identify profitable and loss-making products, analyze
customer segments, explore regional sales trends,
and investigate the relationship between discounts
and profitability.

The project uses the Sample Superstore dataset and
demonstrates an end-to-end data analytics workflow.

It is designed for beginners who want practical
experience working with business datasets.

## Project Objectives

- Work with a real-world retail dataset.
- Clean and preprocess business data.
- Analyze sales and profitability.
- Identify high-performing product categories.
- Compare regional business performance.
- Analyze customer segments.
- Investigate discount and profit relationships.
- Generate business visualizations.
- Prepare a structured analytical report.

## Dataset

Sample Superstore Sales Dataset:

https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

Download the CSV file and save it as:

data/superstore.csv

The dataset contains order details, customer
information, product categories, sales, quantity,
discount, profit, and regional information.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
real-world-retail-data-analysis/
│
├── data/
│   └── superstore.csv
│
├── output/
│   ├── sales_by_category.png
│   ├── profit_by_region.png
│   ├── monthly_sales_trend.png
│   ├── top_products.png
│   ├── customer_segment_analysis.png
│   ├── discount_vs_profit.png
│   ├── correlation_heatmap.png
│   └── analysis_report.md
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/real-world-retail-data-analysis.git
```

### Step 2: Navigate to the project directory

```bash
cd real-world-retail-data-analysis
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Add the dataset

Place the downloaded CSV file inside the data
folder and rename it to superstore.csv.

### Step 5: Run the project

```bash
python main.py
```

## Analysis Performed

### 1. Data Exploration

- Dataset information
- Statistical summaries
- Missing value analysis
- Duplicate detection

### 2. Data Cleaning

- Remove duplicate records.
- Convert date columns.
- Handle missing numerical values.
- Handle missing categorical values.

### 3. Sales Analysis

- Total sales
- Total profit
- Total orders
- Average order sales
- Total units sold

### 4. Product Analysis

- Category-wise sales
- Top 10 products
- Product profitability

### 5. Regional Analysis

- Regional sales performance
- Regional profitability

### 6. Customer Analysis

- Customer segment performance
- Sales contribution by segment

### 7. Discount Analysis

Explore the relationship between discount
percentages and profit.

### 8. Correlation Analysis

Analyze relationships between sales,
quantity, discount, and profit.

## Visualizations

The project generates:

- Sales by Product Category
- Profit by Region
- Monthly Sales Trend
- Top 10 Products
- Customer Segment Analysis
- Discount vs Profit Scatter Plot
- Correlation Heatmap

## Business Insights

The analysis helps identify:

- Highest revenue-generating category.
- Most profitable region.
- Top-performing products.
- Highest-performing customer segment.
- Monthly sales patterns.
- Loss-making product subcategories.
- Relationships between discounts and profit.

## Expected Learning Outcomes

After completing this project, you will understand:

- How to analyze business datasets.
- How to perform end-to-end data analysis.
- How to calculate business performance metrics.
- How to identify patterns and trends.
- How to visualize business information.
- How to prepare analytical reports.
- How to communicate data-driven recommendations.

## Future Improvements

- Build an interactive Streamlit dashboard.
- Add customer segmentation using clustering.
- Develop a sales forecasting model.
- Analyze shipping performance.
- Perform advanced profitability analysis.
- Add automated business reports.
- Deploy the dashboard online.

## Important Note

The project uses an educational Sample Superstore
dataset. Findings are specific to the dataset and
should not be treated as current business results.

## Author

Your Name

## License

This project is available under the MIT License.

## Star

If you find this project useful, please give it a star on GitHub!