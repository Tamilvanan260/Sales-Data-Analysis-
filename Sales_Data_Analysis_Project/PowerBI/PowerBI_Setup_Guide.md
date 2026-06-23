# 📊 Power BI Dashboard – Setup & Build Guide

This guide walks you through building the complete **Sales Analytics Dashboard**
in Microsoft Power BI Desktop using the provided dataset.

---

## 📥 Step 1 – Load the Data

1. Open **Power BI Desktop** (free download: https://powerbi.microsoft.com)
2. Click **Home → Get Data → Text/CSV**
3. Navigate to `../Dataset/sales_data.csv` → Click **Load**
4. In Power Query Editor:
   - Change `Order_Date` type → **Date**
   - Change `Quantity` → **Whole Number**
   - Change `Sales`, `Profit`, `Unit_Price`, `Discount` → **Decimal Number**
5. Click **Close & Apply**

---

## 📐 Step 2 – Create DAX Measures

In the **Data** pane, right-click `sales_data` → **New Measure**:

```dax
Total Sales = SUM(sales_data[Sales])

Total Profit = SUM(sales_data[Profit])

Total Orders = DISTINCTCOUNT(sales_data[Order_ID])

Avg Sales = AVERAGE(sales_data[Sales])

Profit Margin % = DIVIDE([Total Profit], [Total Sales]) * 100

Customer Count = DISTINCTCOUNT(sales_data[Customer_ID])

Sales Growth % = 
    VAR CY = [Total Sales]
    VAR PY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Calendar'[Date]))
    RETURN DIVIDE(CY - PY, PY) * 100
```

---

## 🖥️ Step 3 – Page 1: Executive Overview

### KPI Cards (top row)
- Insert **4 Card visuals**
- Assign: Total Sales | Total Profit | Total Orders | Customer Count
- Format: Bold title, large font, background color per KPI

### Monthly Sales Trend (Line Chart)
- Visual: **Line Chart**
- X-Axis: `Order_Date` (Month hierarchy)
- Y-Axis: `Total Sales`
- Format: Blue line, grid off, data labels on

### Sales by Category (Donut Chart)
- Visual: **Donut Chart**
- Legend: `Category`
- Values: `Total Sales`

### Sales by Region (Bar Chart)
- Visual: **Clustered Bar Chart**
- Y-Axis: `Region`
- X-Axis: `Total Sales`
- Sort: Descending by Total Sales

### Slicers
- Add 3 **Slicer** visuals:
  - `Year` → Dropdown style
  - `Region` → Dropdown style
  - `Category` → Tile style

---

## 📦 Step 4 – Page 2: Product Analysis

### Top Selling Products
- Visual: **Bar Chart**
- Y-Axis: `Product_Name`
- X-Axis: `Total Sales`
- Filter: Top N = 15 by Total Sales

### Category Treemap
- Visual: **Treemap**
- Group: `Category`
- Values: `Total Sales`
- Detail: `Sub_Category`

### Product Performance Table
- Visual: **Table**
- Columns: Product_Name | Category | Total Sales | Total Profit | Profit Margin %
- Conditional formatting on Profit Margin % column

---

## 👥 Step 5 – Page 3: Customer Analysis

### Top Customers Bar Chart
- Visual: **Bar Chart**
- Y-Axis: `Customer_Name`
- X-Axis: `Total Sales`
- Filter: Top N = 10

### Payment Mode Pie
- Visual: **Pie Chart**
- Legend: `Payment_Mode`
- Values: Count of `Order_ID`

### Customer Scatter
- Visual: **Scatter Chart**
- X-Axis: Count of Orders per customer
- Y-Axis: Total Sales per customer
- Size: Total Profit per customer

---

## 🎨 Step 6 – Theme & Formatting

Apply this colour theme:
- Primary: `#1565C0` (Deep Blue)
- Accent:  `#2196F3` (Blue)
- Success: `#4CAF50` (Green)
- Warning: `#FF9800` (Orange)
- Background: `#F8F9FA` (Light Grey)
- Page background: White

**Font:** Segoe UI throughout  
**Title text size:** 14pt Bold  
**Data labels:** 10pt

---

## 💾 Step 7 – Save & Publish

1. **File → Save As** → `Sales_Dashboard.pbix`
2. To publish to Power BI Service: **Home → Publish → My Workspace**
3. To export as PDF: **File → Export → Export to PDF**

---

*Guide by Tamilvanan I | Sri Krishna Adithya College of Arts & Science*
