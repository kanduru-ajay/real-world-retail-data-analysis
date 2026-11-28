# Real-World Retail Sales and Profitability Analysis Using Python

## 📌 Project Overview

This project focuses on analyzing real-world retail sales data using Python to discover business insights, identify sales trends, evaluate product profitability, and understand customer purchasing patterns.

The project uses the Sample Superstore dataset to perform end-to-end data analysis, including data cleaning, preprocessing, statistical analysis, data visualization, and business reporting.

The main objective is to understand how businesses can use data to make better decisions and improve their overall performance.

This project is designed for beginners who want practical experience in Data Analytics and Data Science.

---

## 🎯 Project Objectives

- Work with a real-world retail dataset.
- Clean and preprocess raw business data.
- Analyze sales and profit performance.
- Identify high-performing and low-performing products.
- Compare regional sales performance.
- Understand customer segments.
- Analyze the relationship between discounts and profitability.
- Identify monthly sales trends.
- Create meaningful data visualizations.
- Generate a structured business analysis report.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualizations |
| Jupyter Notebook / VS Code | Development environment |

---

## 📂 Dataset Information

**Dataset:** Sample Superstore Dataset

**Source:** Kaggle

Dataset Link:
https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

The dataset contains retail transaction records, customer information, product details, sales, discounts, and profit information.

### Dataset Columns

| Column | Description |
|---|---|
| Order ID | Unique order identifier |
| Order Date | Date when the order was placed |
| Ship Date | Date when the order was shipped |
| Ship Mode | Shipping method |
| Customer ID | Unique customer identifier |
| Customer Name | Customer name |
| Segment | Customer segment |
| Country | Country name |
| City | City name |
| State | State name |
| Region | Sales region |
| Product Name | Name of the product |
| Category | Product category |
| Sub-Category | Product subcategory |
| Sales | Sales revenue |
| Quantity | Number of units sold |
| Discount | Discount percentage |
| Profit | Profit or loss generated |

**Note:** Download the dataset from Kaggle, place the CSV file inside the `data` folder, and rename it to `superstore.csv`.

---

## 📁 Project Structure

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
│   ├── analysis_report.md
│   ├── cleaned_superstore.csv
│   ├── category_summary.csv
│   └── region_summary.csv
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/kanduru-ajay/real-world-retail-data-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd real-world-retail-data-analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Download the Dataset

Download the Sample Superstore CSV dataset from Kaggle.

Place the downloaded file inside the `data` folder.

Rename it to:

```text
superstore.csv
```

### Step 5: Run the Python Program

```bash
python main.py
```

### Step 6: View the Results

After execution, check the `output` folder.

It will contain generated charts, cleaned data, summary files, and the business analysis report.

---

## 🔍 Analysis Performed

### 1. Data Exploration

- Understand dataset structure.
- Check column names and data types.
- Identify missing values.
- Detect duplicate records.
- Generate statistical summaries.

### 2. Data Cleaning and Preprocessing

- Remove duplicate records.
- Convert date columns into datetime format.
- Handle missing numerical values.
- Handle missing categorical values.
- Prepare data for analysis.

### 3. Feature Engineering

Create additional useful columns:

- Year
- Month
- Month-Year
- Profit Margin
- Discount Percentage

Profit Margin Formula:

Profit Margin = (Profit / Sales) × 100

### 4. Sales Performance Analysis

Analyze:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Total Units Sold
- Average Sales per Order

### 5. Product Category Analysis

Identify which product categories generate the highest sales and understand their contribution to business performance.

### 6. Regional Analysis

Compare different sales regions to identify high-performing and low-performing areas.

### 7. Monthly Sales Trend Analysis

Analyze sales over time to identify monthly patterns and changes in business performance.

### 8. Top Product Analysis

Identify the top 10 products based on total sales.

### 9. Customer Segment Analysis

Compare Consumer, Corporate, and Home Office segments based on sales and profitability.

### 10. Discount and Profit Analysis

Investigate how different discount levels relate to profit and identify potentially unprofitable discount strategies.

### 11. Correlation Analysis

Use a correlation matrix and heatmap to understand relationships between numerical variables such as sales, quantity, discounts, and profit.

### 12. Business Report Generation

Generate an analytical report containing important findings, business performance summaries, and recommendations.

---

## 📊 Visualizations Generated

The project generates the following charts:

| Visualization | Purpose |
|---|---|
| Sales by Category | Compare product category sales |
| Profit by Region | Analyze regional profitability |
| Monthly Sales Trend | Understand changes in sales over time |
| Top 10 Products | Identify best-selling products |
| Customer Segment Analysis | Compare customer groups |
| Discount vs Profit | Explore discount and profitability patterns |
| Correlation Heatmap | Understand relationships between numerical variables |

All visualizations are automatically saved in the `output` folder.

---

## 💡 Key Business Insights

This project helps answer important business questions:

1. Which product category generates the highest sales?
2. Which region generates the highest profit?
3. Which products are most successful?
4. Which customer segment contributes the most revenue?
5. Which products or subcategories generate losses?
6. How do discounts relate to profitability?
7. Which months show higher sales performance?
8. What areas of business performance need improvement?

The answers are generated from the dataset when the Python program runs.

---

## 📈 Expected Learning Outcomes

After completing this project, you will understand:

- How to work with real-world business datasets.
- How to perform data cleaning and preprocessing.
- How to analyze sales and profit information.
- How to calculate business performance metrics.
- How to identify trends and patterns.
- How to perform correlation analysis.
- How to create professional visualizations.
- How to generate analytical reports.
- How to communicate business insights using data.

---

## 🚀 Future Improvements

The project can be extended with additional features:

- Build an interactive dashboard using Streamlit.
- Create a Power BI sales dashboard.
- Perform customer segmentation using clustering.
- Develop a machine learning model for sales forecasting.
- Analyze shipping performance.
- Perform advanced customer purchasing analysis.
- Add automated business reporting.
- Deploy the dashboard online.

---

## ⚠️ Important Note

This project uses the Sample Superstore dataset for educational and portfolio purposes.

The results and business insights are specific to the dataset and should not be considered current business performance.

Correlation does not imply causation.

---

## 👨‍💻 Author

**Your Name**

Aspiring Data Analyst | Python | Data Science | Machine Learning

GitHub: https://github.com/kanduru-ajay

---

## 📜 License

This project is available under the MIT License.

---

## ⭐ Support

If you find this project useful for learning Data Analytics and Python, consider giving this repository a star!
