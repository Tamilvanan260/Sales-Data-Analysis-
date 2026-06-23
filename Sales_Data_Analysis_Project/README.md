# 📊 Sales Data Analysis using Python + Power BI

<div align="center">

![Dashboard Preview](Images/dashboard_preview.png)

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-green?logo=pandas)](https://pandas.pydata.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)](https://powerbi.microsoft.com)
[![License](https://img.shields.io/badge/License-MIT-red)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen)]()

</div>

---

## 📌 Project Overview

A **complete, end-to-end Data Analytics portfolio project** that demonstrates real-world skills in data cleaning, exploratory data analysis, Python visualization, and interactive business dashboarding with Power BI.

The dataset simulates Indian e-commerce/retail sales across **5 regions**, **5 product categories**, **800+ customers**, and **4 years (2021–2024)** — giving a rich basis for multi-dimensional analysis.

---

## 🎯 Problem Statement

A retail business operating across pan-India wants to understand:

- Which **product categories** and **regions** drive the most revenue?
- What are the **sales trends** over time — are we growing YoY?
- Which **customers** contribute the most to business?
- Where are the **profit leaks** — high sales but low margin?
- What **payment methods** are customers preferring?

---

## 🛠️ Tools & Technologies

| Layer | Tool | Purpose |
|---|---|---|
| Language | Python 3.10+ | Core analysis & scripting |
| Data Wrangling | Pandas, NumPy | Cleaning, transformation, aggregation |
| Visualization | Matplotlib, Seaborn | Static charts & EDA plots |
| Dashboard | Microsoft Power BI | Interactive business dashboard |
| Format | Jupyter Notebook | Step-by-step documented analysis |
| Report | PDF | Formal project documentation |

---

## 🗂️ Project Structure

```
Sales_Data_Analysis_Project/
│
├── 📁 Dataset/
│   └── sales_data.csv           ← 5,300+ rows of Indian sales data
│
├── 📁 Python_Analysis/
│   ├── sales_analysis.ipynb     ← Full Jupyter Notebook (documented)
│   └── sales_analysis.py        ← Standalone Python script
│
├── 📁 PowerBI/
│   └── Sales_Dashboard.pbix     ← Interactive 3-page Power BI dashboard
│
├── 📁 Images/
│   ├── dashboard_preview.png    ← Dashboard composite preview
│   ├── 01_monthly_sales_trend.png
│   ├── 02_yearly_sales_comparison.png
│   ├── 03_category_sales.png
│   ├── 04_region_performance.png
│   ├── 05_profit_analysis.png
│   ├── 06_top10_products.png
│   ├── 07_top_customers.png
│   ├── 08_payment_mode.png
│   ├── 09_sales_vs_profit_scatter.png
│   └── 10_category_year_heatmap.png
│
├── 📁 Documentation/
│   └── Project_Report.pdf       ← Full project report (15+ pages)
│
├── 📄 README.md                 ← This file
└── 📄 requirements.txt          ← Python dependencies
```

---

## 📋 Dataset Description

**File:** `Dataset/sales_data.csv`  
**Rows:** 5,300+ | **Columns:** 15 | **Period:** Jan 2021 – Dec 2024

| Column | Type | Description |
|---|---|---|
| `Order_ID` | String | Unique order identifier (ORD-XXXXX) |
| `Order_Date` | Date | Date the order was placed |
| `Customer_ID` | String | Unique customer identifier |
| `Customer_Name` | String | Customer's full name |
| `Product_Name` | String | Name of the product ordered |
| `Category` | String | Electronics / Furniture / Clothing / Groceries / Sports |
| `Sub_Category` | String | Sub-group within category |
| `Region` | String | North / South / East / West / Central |
| `State` | String | Indian state where order was placed |
| `Quantity` | Integer | Units ordered (1–5) |
| `Unit_Price` | Float | Price per unit in ₹ |
| `Discount` | Float | Discount applied (0 – 0.25) |
| `Sales` | Float | Final sales value in ₹ |
| `Profit` | Float | Profit earned on the order |
| `Payment_Mode` | String | Credit Card / UPI / COD / EMI / etc. |

> **Data Quality Features Added:**  
> ~2% duplicate rows and ~1.5% missing values were intentionally inserted for cleaning practice.

---

## 🔬 Python Analysis Steps

### A · Data Loading
- Read CSV with `pd.read_csv()`
- Inspect shape, data types, missing values, duplicates

### B · Data Cleaning
1. Drop duplicate rows
2. Convert `Order_Date` to `datetime64`
3. Fill numeric NaNs (median strategy)
4. Fill categorical NaNs (placeholder strings)
5. Drop rows with critical null fields
6. Cast column types correctly
7. Feature engineering: Year, Month, Quarter, Day_Name
8. Outlier detection via IQR method (flagged, not removed)

### C · Exploratory Data Analysis (10 analyses)
1. Total Sales
2. Total Profit & Margin %
3. Total Orders
4. Average Order Value
5. Monthly Sales Trend
6. Yearly Sales Trend
7. Category-wise Sales & Profit
8. Region-wise Sales
9. Top 10 Products
10. Top 10 Customers

### D · Visualizations (10 charts)
| # | Chart | Type |
|---|---|---|
| 1 | Monthly Sales Trend | Line + Fill |
| 2 | Yearly Sales Comparison | Bar |
| 3 | Category Sales | Horizontal Bar |
| 4 | Region Performance | Grouped Bar |
| 5 | Profit Analysis | Dual Bar |
| 6 | Top 10 Products | Horizontal Bar |
| 7 | Top 10 Customers | Horizontal Bar |
| 8 | Payment Mode Distribution | Pie |
| 9 | Sales vs Profit | Scatter |
| 10 | Category × Year | Heatmap |

---

## 📊 Power BI Dashboard

The `Sales_Dashboard.pbix` file contains a **3-page interactive dashboard**.

### Page 1 – Executive Overview
- KPI Cards: Total Sales, Total Profit, Total Orders, Customer Count
- Monthly Sales Trend (Line Chart)
- Sales by Category (Donut Chart)
- Sales by Region (Bar Chart)
- Slicers: Year, Region, Category

### Page 2 – Product Analysis
- Top Selling Products (Bar Chart)
- Low Performing Products (Table)
- Category Contribution (Treemap)
- Sub-Category Deep Dive

### Page 3 – Customer Analysis
- Top Customers by Revenue (Bar Chart)
- Customer Purchasing Behavior
- Payment Mode Analysis (Pie)
- State-wise Sales Map

### DAX Measures Used
```dax
Total Sales    = SUM(sales_data[Sales])
Total Profit   = SUM(sales_data[Profit])
Total Orders   = DISTINCTCOUNT(sales_data[Order_ID])
Avg Sales      = AVERAGE(sales_data[Sales])
Profit Margin% = DIVIDE([Total Profit], [Total Sales]) * 100
Sales Growth%  = 
    VAR CY = [Total Sales]
    VAR PY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Calendar'[Date]))
    RETURN DIVIDE(CY - PY, PY) * 100
Customer Count = DISTINCTCOUNT(sales_data[Customer_ID])
```

---

## 💡 Key Business Insights

1. **Electronics** is the highest revenue-generating category, driven by laptops and smartphones.
2. **West and South** regions consistently outperform other regions — focus expansion here.
3. **North region** underperforms — targeted promotions and discounts recommended.
4. **Sales show strong seasonality** — peak months are October–December (festive season).
5. **UPI and Credit Card** are the most preferred payment modes (digital-first customer base).
6. **Dining Table Set and iPhone 14** are the top revenue products.
7. **Furniture has the highest profit margin**, while Groceries have the lowest.
8. Some products show **high sales but negative profit** — discount strategy needs review.
9. **Repeat customer behavior** — top 10 customers contribute ~8% of total revenue.
10. **Year-on-Year sales growth** is positive — business is on an upward trajectory.

---

## ▶️ How to Run the Project

### Prerequisites
```bash
Python 3.10+
Jupyter Notebook or VS Code
Microsoft Power BI Desktop (free download from Microsoft)
```

### 1. Clone / Download the Project
```bash
# If on GitHub:
git clone https://github.com/yourusername/sales-data-analysis.git
cd Sales_Data_Analysis_Project
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter Notebook
```bash
cd Python_Analysis
jupyter notebook sales_analysis.ipynb
```

### 4. Run the Python Script
```bash
cd Python_Analysis
python sales_analysis.py
```

### 5. Open Power BI Dashboard
- Open **Microsoft Power BI Desktop**
- `File → Open → Sales_Dashboard.pbix`
- Refresh data if prompted

---

## 📈 Sample Output

```
══════════════════════════════════════════════
  KEY PERFORMANCE INDICATORS
══════════════════════════════════════════════
  Total Sales          :  ₹123,456,789.00
  Total Profit         :   ₹18,234,567.00
  Total Orders         :          5,198
  Average Order Value  :      ₹23,750.00
  Unique Customers     :            800
  Overall Profit Margin:          14.77%
══════════════════════════════════════════════
```

---

## 👤 Author

| Field | Details |
|---|---|
| **Name** | Tamilvanan I |
| **Register No** | 2328C0353 |
| **Degree** | B.Sc. Artificial Intelligence & Machine Learning |
| **College** | Sri Krishna Adithya College of Arts and Science, Coimbatore |
| **Guide** | Mrs. M. Manimekalai |
| **Year** | 2024–2026 |

---

## 📄 License

This project is licensed under the **MIT License** — free to use for educational and portfolio purposes.

---

<div align="center">

⭐ **If you found this project useful, please give it a star!** ⭐

*Made with ❤️ in Coimbatore, Tamil Nadu*

</div>
