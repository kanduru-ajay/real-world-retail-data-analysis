# =====================================================
# REAL-WORLD DATA SCIENCE PROJECT
# Project: Retail Sales and Profitability Analysis
# Author: K Ajay
# =====================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Visualization style
sns.set_theme(style="whitegrid")

# Create output folder
os.makedirs("output", exist_ok=True)

print("\n===== RETAIL BUSINESS ANALYSIS =====\n")


# =====================================================
# STEP 1: LOAD DATASET
# =====================================================

df = pd.read_csv("data/superstore.csv")

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

print("First Five Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nAvailable Columns:")
print(df.columns.tolist())


# =====================================================
# STEP 2: VALIDATE REQUIRED COLUMNS
# =====================================================

required_columns = [
    "Order ID",
    "Order Date",
    "Customer ID",
    "Segment",
    "Region",
    "Category",
    "Sub-Category",
    "Product Name",
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Dataset is missing columns: {missing_columns}"
    )

print("\nRequired columns validated successfully.")


# =====================================================
# STEP 3: DATA EXPLORATION
# =====================================================

print("\n===== DATA EXPLORATION =====")

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())


# =====================================================
# STEP 4: DATA CLEANING
# =====================================================

print("\n===== DATA CLEANING =====")

# Remove exact duplicate records
df = df.drop_duplicates().copy()

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)

# Remove records without valid order dates
df = df.dropna(subset=["Order Date"])

# Fill missing categorical values
categorical_columns = [
    "Segment",
    "Region",
    "Category",
    "Sub-Category",
    "Product Name"
]

for column in categorical_columns:

    df[column] = df[column].fillna("Unknown")

# Fill missing numeric values
numeric_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

for column in numeric_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    df[column] = df[column].fillna(
        df[column].median()
    )

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# =====================================================
# STEP 5: FEATURE ENGINEERING
# =====================================================

print("\n===== FEATURE ENGINEERING =====")

# Extract year and month
df["Year"] = df["Order Date"].dt.year

df["Month"] = df["Order Date"].dt.month

df["Month_Year"] = df["Order Date"].dt.to_period(
    "M"
).astype(str)

# Calculate profit margin
df["Profit_Margin"] = np.where(
    df["Sales"] != 0,
    (df["Profit"] / df["Sales"]) * 100,
    np.nan
)

# Create discount percentage for analysis
# The source dataset stores discounts as decimals.
df["Discount_Percentage"] = df["Discount"] * 100

print("\nNew Columns Created:")
print(
    df[
        [
            "Year",
            "Month",
            "Profit_Margin",
            "Discount_Percentage"
        ]
    ].head()
)


# =====================================================
# STEP 6: OVERALL BUSINESS PERFORMANCE
# =====================================================

print("\n===== BUSINESS PERFORMANCE =====")

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_orders = df["Order ID"].nunique()

total_customers = df["Customer ID"].nunique()

total_units = df["Quantity"].sum()

average_order_sales = total_sales / total_orders

overall_profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

print("Total Sales:", round(total_sales, 2))

print("Total Profit:", round(total_profit, 2))

print("Total Orders:", total_orders)

print("Total Customers:", total_customers)

print("Total Units Sold:", total_units)

print(
    "Average Sales per Order:",
    round(average_order_sales, 2)
)

print(
    "Overall Profit Margin:",
    round(overall_profit_margin, 2),
    "%"
)


# =====================================================
# STEP 7: CATEGORY PERFORMANCE ANALYSIS
# =====================================================

print("\n===== CATEGORY ANALYSIS =====")

category_analysis = df.groupby(
    "Category"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Units_Sold=("Quantity", "sum")
).sort_values(
    "Total_Sales",
    ascending=False
)

print(category_analysis)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=category_analysis.reset_index(),
    x="Category",
    y="Total_Sales",
    hue="Category",
    palette="viridis",
    legend=False
)

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("output/sales_by_category.png")
plt.close()


# =====================================================
# STEP 8: REGIONAL PROFIT ANALYSIS
# =====================================================

print("\n===== REGIONAL ANALYSIS =====")

region_analysis = df.groupby(
    "Region"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values(
    "Total_Profit",
    ascending=False
)

print(region_analysis)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=region_analysis.reset_index(),
    x="Region",
    y="Total_Profit",
    hue="Region",
    palette="coolwarm",
    legend=False
)

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig("output/profit_by_region.png")
plt.close()


# =====================================================
# STEP 9: MONTHLY SALES TREND
# =====================================================

print("\n===== MONTHLY SALES TREND =====")

monthly_sales = df.groupby(
    "Month_Year"
)["Sales"].sum().sort_index()

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2,
    color="blue"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/monthly_sales_trend.png")
plt.close()


# =====================================================
# STEP 10: TOP 10 PRODUCTS
# =====================================================

print("\n===== TOP PRODUCTS =====")

top_products = df.groupby(
    "Product Name"
)["Sales"].sum().sort_values(
    ascending=False
).head(10)

print(top_products)

plt.figure(figsize=(11, 6))

top_products.sort_values().plot(
    kind="barh",
    color="teal"
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig("output/top_products.png")
plt.close()


# =====================================================
# STEP 11: CUSTOMER SEGMENT ANALYSIS
# =====================================================

print("\n===== CUSTOMER SEGMENT ANALYSIS =====")

segment_analysis = df.groupby(
    "Segment"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Customers=("Customer ID", "nunique")
)

print(segment_analysis)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=segment_analysis.reset_index(),
    x="Segment",
    y="Total_Sales",
    hue="Segment",
    palette="Set2",
    legend=False
)

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("output/customer_segment_analysis.png")
plt.close()


# =====================================================
# STEP 12: DISCOUNT VS PROFIT ANALYSIS
# =====================================================

print("\n===== DISCOUNT ANALYSIS =====")

discount_analysis = df.groupby(
    "Discount_Percentage"
).agg(
    Average_Profit=("Profit", "mean"),
    Total_Sales=("Sales", "sum")
)

print(discount_analysis)

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Discount_Percentage",
    y="Profit",
    hue="Category",
    alpha=0.6
)

plt.title("Discount Percentage vs Profit")
plt.xlabel("Discount Percentage")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig("output/discount_vs_profit.png")
plt.close()


# =====================================================
# STEP 13: CORRELATION ANALYSIS
# =====================================================

print("\n===== CORRELATION ANALYSIS =====")

correlation_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
    "Profit_Margin"
]

correlation = df[
    correlation_columns
].corr()

print(correlation.round(2))

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Retail Business Correlation Heatmap")

plt.tight_layout()

plt.savefig("output/correlation_heatmap.png")
plt.close()


# =====================================================
# STEP 14: IDENTIFY LOSS-MAKING SUBCATEGORIES
# =====================================================

print("\n===== PROFITABILITY ANALYSIS =====")

subcategory_analysis = df.groupby(
    "Sub-Category"
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values(
    "Total_Profit"
)

print(subcategory_analysis)

loss_making = subcategory_analysis[
    subcategory_analysis["Total_Profit"] < 0
]

print("\nLoss-Making Subcategories:")
print(loss_making)


# =====================================================
# STEP 15: GENERATE BUSINESS REPORT
# =====================================================

print("\n===== GENERATING BUSINESS REPORT =====")

best_category = category_analysis[
    "Total_Sales"
].idxmax()

best_region = region_analysis[
    "Total_Profit"
].idxmax()

best_segment = segment_analysis[
    "Total_Sales"
].idxmax()

best_product = top_products.index[0]

highest_month = monthly_sales.idxmax()

report = f"""
# RETAIL SALES AND PROFITABILITY REPORT

## 1. Project Overview

This project analyzes retail transaction data
to understand sales, profit, customer segments,
and regional business performance.

## 2. Overall Business Performance

- Total Sales: {total_sales:.2f}
- Total Profit: {total_profit:.2f}
- Total Orders: {total_orders}
- Total Customers: {total_customers}
- Total Units Sold: {total_units}
- Average Order Sales: {average_order_sales:.2f}
- Profit Margin: {overall_profit_margin:.2f}%

## 3. Category Analysis

Best Sales Category: {best_category}

## 4. Regional Analysis

Best Profit-Generating Region: {best_region}

## 5. Customer Analysis

Highest Sales Customer Segment: {best_segment}

## 6. Product Analysis

Top Product by Sales: {best_product}

## 7. Monthly Sales Analysis

Highest Sales Month: {highest_month}

## 8. Loss-Making Subcategories

{loss_making.to_string()}

## 9. Business Recommendations

- Investigate products with negative profitability.
- Review discount policies and their relationship
  with profit.
- Study high-performing product categories.
- Analyze regional business performance.
- Improve strategies for customer segments.

## 10. Conclusion

This analysis demonstrates how real-world
retail data can be transformed into useful
business insights using Python.

The findings can support better business
planning and data-driven decisions.

Note: Results describe this dataset and do not
establish causal relationships.
"""

with open(
    "output/analysis_report.md",
    "w",
    encoding="utf-8"
) as file:

    file.write(report)


# =====================================================
# STEP 16: SAVE CLEANED DATA
# =====================================================

df.to_csv(
    "output/cleaned_superstore.csv",
    index=False
)

category_analysis.to_csv(
    "output/category_summary.csv"
)

region_analysis.to_csv(
    "output/region_summary.csv"
)

print("\nCleaned data and reports saved successfully!")


# =====================================================
# STEP 17: PROJECT SUMMARY
# =====================================================

print("\n===== FINAL PROJECT SUMMARY =====")

print("Total Sales:", round(total_sales, 2))

print("Total Profit:", round(total_profit, 2))

print("Best Category:", best_category)

print("Best Region:", best_region)

print("Best Customer Segment:", best_segment)

print("Top Product:", best_product)

print("Highest Sales Month:", highest_month)

print("\nAll charts saved in the output folder.")

print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")