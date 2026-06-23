# =============================================================================
# Sales Data Analysis – Complete Python Script
# Project  : Sales Data Analysis using Python + Power BI
# Author   : Tamilvanan I  |  Register No: 2328C0353
# College  : Sri Krishna Adithya College of Arts and Science, Coimbatore
# Guide    : Mrs. M. Manimekalai
# =============================================================================

# ── Imports ───────────────────────────────────────────────────────────────────
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')           # Non-interactive backend (safe for scripts)
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.join(os.path.dirname(__file__), '..')
DATA_PATH  = os.path.join(BASE_DIR, 'Dataset', 'sales_data.csv')
IMAGE_DIR  = os.path.join(BASE_DIR, 'Images')
os.makedirs(IMAGE_DIR, exist_ok=True)

# ── Global style ──────────────────────────────────────────────────────────────
sns.set_theme(style='darkgrid')
PALETTE = ['#2196F3','#4CAF50','#FF9800','#F44336','#9C27B0',
           '#00BCD4','#FF5722','#8BC34A','#E91E63','#3F51B5']
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                     'axes.titlesize': 14, 'axes.titleweight': 'bold'})


# =============================================================================
# SECTION A – DATA LOADING
# =============================================================================
def load_data(path: str) -> pd.DataFrame:
    """Read CSV file and display basic information."""
    print("=" * 65)
    print("  SECTION A – DATA LOADING")
    print("=" * 65)

    df = pd.read_csv(path)

    print(f"\n[✓] Dataset loaded successfully from:\n    {path}\n")
    print("First 5 rows:")
    print(df.head().to_string())
    print(f"\nShape  : {df.shape[0]:,} rows × {df.shape[1]} columns")
    print("\nData Types:")
    print(df.dtypes.to_string())
    print("\nMissing Values per Column:")
    print(df.isnull().sum().to_string())
    print(f"\nDuplicate Rows : {df.duplicated().sum()}")

    return df


# =============================================================================
# SECTION B – DATA CLEANING
# =============================================================================
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values, duplicates, types, and outliers."""
    print("\n" + "=" * 65)
    print("  SECTION B – DATA CLEANING")
    print("=" * 65)

    original_rows = len(df)

    # 1. Remove duplicate rows
    df.drop_duplicates(inplace=True)
    print(f"\n[1] Duplicates removed : {original_rows - len(df)}")

    # 2. Convert Order_Date to datetime
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
    print(f"[2] Order_Date converted to datetime")

    # 3. Fill numeric missing values
    df['Discount'].fillna(0, inplace=True)
    df['Profit'].fillna(df['Profit'].median(), inplace=True)
    df['Sales'].fillna(df['Sales'].median(), inplace=True)
    print(f"[3] Numeric NaNs filled (Discount→0, Profit/Sales→median)")

    # 4. Fill categorical missing values
    df['Customer_Name'].fillna('Unknown Customer', inplace=True)
    df['Payment_Mode'].fillna('Unknown', inplace=True)
    df['State'].fillna('Unknown', inplace=True)
    print(f"[4] Categorical NaNs filled with placeholder strings")

    # 5. Drop rows where critical columns are still null
    before = len(df)
    df.dropna(subset=['Order_Date', 'Category', 'Region', 'Sales'], inplace=True)
    print(f"[5] Critical-null rows dropped : {before - len(df)}")

    # 6. Correct data types
    df['Quantity']   = df['Quantity'].astype(int)
    df['Unit_Price'] = df['Unit_Price'].astype(float)
    df['Sales']      = df['Sales'].astype(float)
    df['Profit']     = df['Profit'].astype(float)
    print(f"[6] Numeric column dtypes corrected")

    # 7. Feature engineering – date parts
    df['Year']       = df['Order_Date'].dt.year
    df['Month']      = df['Order_Date'].dt.month
    df['Month_Name'] = df['Order_Date'].dt.strftime('%b')
    df['Quarter']    = df['Order_Date'].dt.quarter
    df['Day_Name']   = df['Order_Date'].dt.day_name()
    print(f"[7] Date feature columns created (Year, Month, Quarter, …)")

    # 8. Outlier check (IQR method – report only, do not drop)
    Q1  = df['Sales'].quantile(0.25)
    Q3  = df['Sales'].quantile(0.75)
    IQR = Q3 - Q1
    lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
    outliers = df[(df['Sales'] < lower) | (df['Sales'] > upper)]
    print(f"[8] Sales outliers detected (IQR): {len(outliers)} rows "
          f"(kept – valid business data)")

    print(f"\nClean dataset : {len(df):,} rows × {df.shape[1]} columns ✓")
    return df


# =============================================================================
# SECTION C – EXPLORATORY DATA ANALYSIS
# =============================================================================
def run_eda(df: pd.DataFrame) -> dict:
    """Compute key business metrics and return as a dict."""
    print("\n" + "=" * 65)
    print("  SECTION C – EXPLORATORY DATA ANALYSIS")
    print("=" * 65)

    results = {}

    # ── KPIs ─────────────────────────────────────────────────────────────────
    results['total_sales']   = df['Sales'].sum()
    results['total_profit']  = df['Profit'].sum()
    results['total_orders']  = df['Order_ID'].nunique()
    results['avg_order_val'] = df.groupby('Order_ID')['Sales'].sum().mean()
    results['total_cust']    = df['Customer_ID'].nunique()
    results['profit_margin'] = (results['total_profit'] / results['total_sales']) * 100

    print(f"\n── KEY PERFORMANCE INDICATORS ───────────────────────────")
    print(f"  Total Sales          : ₹{results['total_sales']:>14,.2f}")
    print(f"  Total Profit         : ₹{results['total_profit']:>14,.2f}")
    print(f"  Total Orders         : {results['total_orders']:>15,}")
    print(f"  Average Order Value  : ₹{results['avg_order_val']:>14,.2f}")
    print(f"  Unique Customers     : {results['total_cust']:>15,}")
    print(f"  Overall Profit Margin: {results['profit_margin']:>14.2f}%")

    # ── Monthly Sales Trend ───────────────────────────────────────────────────
    monthly = (df.groupby(['Year','Month','Month_Name'])['Sales']
                 .sum()
                 .reset_index()
                 .sort_values(['Year','Month']))
    results['monthly'] = monthly
    print("\n── MONTHLY SALES TREND (last 6 months) ──────────────────")
    print(monthly.tail(6)[['Year','Month_Name','Sales']].to_string(index=False))

    # ── Yearly Sales Trend ────────────────────────────────────────────────────
    yearly = df.groupby('Year')['Sales'].sum().reset_index()
    results['yearly'] = yearly
    print("\n── YEARLY SALES ─────────────────────────────────────────")
    print(yearly.to_string(index=False))

    # ── Category-wise Sales ───────────────────────────────────────────────────
    cat_sales = (df.groupby('Category')
                   .agg(Sales=('Sales','sum'), Profit=('Profit','sum'),
                        Orders=('Order_ID','count'))
                   .assign(Margin=lambda x: x['Profit']/x['Sales']*100)
                   .sort_values('Sales', ascending=False))
    results['cat_sales'] = cat_sales
    print("\n── CATEGORY-WISE ANALYSIS ───────────────────────────────")
    print(cat_sales.to_string())

    # ── Region-wise Sales ─────────────────────────────────────────────────────
    reg_sales = (df.groupby('Region')
                   .agg(Sales=('Sales','sum'), Profit=('Profit','sum'))
                   .sort_values('Sales', ascending=False))
    results['reg_sales'] = reg_sales
    print("\n── REGION-WISE SALES ────────────────────────────────────")
    print(reg_sales.to_string())

    # ── Top 10 Products ───────────────────────────────────────────────────────
    top10_prod = (df.groupby('Product_Name')['Sales']
                    .sum().nlargest(10).reset_index())
    results['top10_prod'] = top10_prod
    print("\n── TOP 10 PRODUCTS ──────────────────────────────────────")
    print(top10_prod.to_string(index=False))

    # ── Top 10 Customers ──────────────────────────────────────────────────────
    top10_cust = (df.groupby(['Customer_ID','Customer_Name'])['Sales']
                    .sum().nlargest(10).reset_index())
    results['top10_cust'] = top10_cust
    print("\n── TOP 10 CUSTOMERS ─────────────────────────────────────")
    print(top10_cust.to_string(index=False))

    return results


# =============================================================================
# SECTION D – VISUALIZATIONS
# =============================================================================
def _save(fig, filename):
    path = os.path.join(IMAGE_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  [saved] {filename}")


def create_visualizations(df: pd.DataFrame, results: dict):
    """Generate and save all required charts."""
    print("\n" + "=" * 65)
    print("  SECTION D – VISUALIZATIONS")
    print("=" * 65)

    # ── 1 · Monthly Sales Trend Line Chart ────────────────────────────────────
    monthly = df.groupby(df['Order_Date'].dt.to_period('M'))['Sales'].sum()
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(range(len(monthly)), monthly.values / 1e6,
            color='#2196F3', linewidth=2.5, marker='o', markersize=4)
    ax.fill_between(range(len(monthly)), monthly.values / 1e6,
                    alpha=0.15, color='#2196F3')
    ax.set_title('📈  Monthly Sales Trend (2021–2024)')
    ax.set_xlabel('Month')
    ax.set_ylabel('Sales (₹ Millions)')
    ax.set_xticks(range(0, len(monthly), 3))
    ax.set_xticklabels([str(p) for p in monthly.index[::3]], rotation=45, ha='right')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.1f}M'))
    _save(fig, '01_monthly_sales_trend.png')

    # ── 2 · Yearly Sales Trend Bar Chart ──────────────────────────────────────
    yearly = results['yearly']
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(yearly['Year'].astype(str), yearly['Sales'] / 1e6,
                  color=PALETTE[:len(yearly)], edgecolor='white', width=0.5)
    for bar, val in zip(bars, yearly['Sales']):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                f'₹{val/1e6:.1f}M', ha='center', fontweight='bold', fontsize=10)
    ax.set_title('📊  Yearly Sales Comparison')
    ax.set_xlabel('Year')
    ax.set_ylabel('Total Sales (₹ Millions)')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.0f}M'))
    _save(fig, '02_yearly_sales_comparison.png')

    # ── 3 · Category Sales Bar Chart ──────────────────────────────────────────
    cat_s = df.groupby('Category')['Sales'].sum().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(cat_s.index, cat_s.values / 1e6,
                   color=PALETTE[:len(cat_s)], edgecolor='white', height=0.6)
    for bar, val in zip(bars, cat_s.values):
        ax.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height() / 2,
                f'₹{val/1e6:.1f}M', va='center', fontweight='bold', fontsize=10)
    ax.set_title('🛍️  Sales by Product Category')
    ax.set_xlabel('Total Sales (₹ Millions)')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.0f}M'))
    _save(fig, '03_category_sales.png')

    # ── 4 · Region Performance Chart ──────────────────────────────────────────
    reg = df.groupby('Region').agg(Sales=('Sales','sum'),
                                   Profit=('Profit','sum')).reset_index()
    reg = reg.sort_values('Sales', ascending=False)
    x, w = np.arange(len(reg)), 0.35
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x - w/2, reg['Sales'] / 1e6,  w, label='Sales',  color='#2196F3', edgecolor='white')
    ax.bar(x + w/2, reg['Profit'] / 1e6, w, label='Profit', color='#4CAF50', edgecolor='white')
    ax.set_xticks(x)
    ax.set_xticklabels(reg['Region'])
    ax.set_title('🌍  Region-wise Sales & Profit Performance')
    ax.set_ylabel('Amount (₹ Millions)')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.0f}M'))
    ax.legend()
    _save(fig, '04_region_performance.png')

    # ── 5 · Profit Analysis ───────────────────────────────────────────────────
    cat_p = (df.groupby('Category')
               .agg(Profit=('Profit','sum'), Sales=('Sales','sum'))
               .reset_index())
    cat_p['Margin'] = (cat_p['Profit'] / cat_p['Sales'] * 100).round(1)
    cat_p.sort_values('Profit', ascending=False, inplace=True)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    axes[0].bar(cat_p['Category'], cat_p['Profit'] / 1e6,
                color=PALETTE[:len(cat_p)], edgecolor='white')
    axes[0].set_title('Total Profit by Category')
    axes[0].set_ylabel('Profit (₹ Millions)')
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.1f}M'))
    axes[0].tick_params(axis='x', rotation=15)
    axes[1].bar(cat_p['Category'], cat_p['Margin'],
                color=PALETTE[:len(cat_p)], edgecolor='white')
    axes[1].set_title('Profit Margin % by Category')
    axes[1].set_ylabel('Profit Margin (%)')
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:.1f}%'))
    axes[1].tick_params(axis='x', rotation=15)
    fig.suptitle('💰  Profit Analysis Dashboard', fontsize=15, fontweight='bold')
    plt.tight_layout()
    _save(fig, '05_profit_analysis.png')

    # ── 6 · Top 10 Products ───────────────────────────────────────────────────
    top10 = df.groupby('Product_Name')['Sales'].sum().nlargest(10).sort_values()
    cmap  = plt.cm.Blues(np.linspace(0.4, 0.9, 10))
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.barh(top10.index, top10.values / 1e6, color=cmap,
                   edgecolor='white', height=0.65)
    for bar, val in zip(bars, top10.values):
        ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height() / 2,
                f'₹{val/1e6:.2f}M', va='center', fontweight='bold', fontsize=9)
    ax.set_title('🏆  Top 10 Products by Sales Revenue')
    ax.set_xlabel('Total Sales (₹ Millions)')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.1f}M'))
    _save(fig, '06_top10_products.png')

    # ── 7 · Top 10 Customers ──────────────────────────────────────────────────
    top_c = df.groupby('Customer_Name')['Sales'].sum().nlargest(10).sort_values()
    cmap2 = plt.cm.Greens(np.linspace(0.4, 0.9, 10))
    fig, ax = plt.subplots(figsize=(12, 7))
    bars = ax.barh(top_c.index, top_c.values / 1e6, color=cmap2,
                   edgecolor='white', height=0.6)
    for bar, val in zip(bars, top_c.values):
        ax.text(bar.get_width() + 0.01, bar.get_y() + bar.get_height() / 2,
                f'₹{val/1e6:.2f}M', va='center', fontweight='bold', fontsize=9)
    ax.set_title('👥  Top 10 Customers by Purchase Value')
    ax.set_xlabel('Total Sales (₹ Millions)')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.2f}M'))
    _save(fig, '07_top_customers.png')

    # ── 8 · Payment Mode Pie Chart ────────────────────────────────────────────
    pay = df['Payment_Mode'].value_counts()
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.pie(pay.values, labels=pay.index, autopct='%1.1f%%',
           colors=PALETTE[:len(pay)], startangle=140,
           pctdistance=0.82,
           wedgeprops=dict(edgecolor='white', linewidth=2))
    ax.set_title('💳  Payment Mode Distribution')
    _save(fig, '08_payment_mode.png')

    # ── 9 · Sales vs Profit Scatter ───────────────────────────────────────────
    cat_list  = df['Category'].unique()
    cat_color = dict(zip(cat_list, PALETTE[:len(cat_list)]))
    fig, ax = plt.subplots(figsize=(10, 6))
    for cat, grp in df.groupby('Category'):
        ax.scatter(grp['Sales'], grp['Profit'], alpha=0.3, s=15,
                   color=cat_color[cat], label=cat)
    ax.axhline(0, color='red', linestyle='--', linewidth=1, alpha=0.7, label='Break-even')
    ax.set_title('📉  Sales vs Profit Scatter (by Category)')
    ax.set_xlabel('Sales (₹)')
    ax.set_ylabel('Profit (₹)')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
    ax.legend(loc='upper left', fontsize=8, markerscale=2)
    _save(fig, '09_sales_vs_profit_scatter.png')

    # ── 10 · Category × Year Heatmap ─────────────────────────────────────────
    pivot = df.pivot_table(values='Sales', index='Category',
                           columns='Year', aggfunc='sum').fillna(0) / 1e6
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(pivot, annot=True, fmt='.1f', cmap='YlOrRd',
                linewidths=0.5, linecolor='white', ax=ax,
                cbar_kws={'label': 'Sales (₹ Millions)'})
    ax.set_title('🗺️  Sales Heatmap: Category × Year (₹ Millions)')
    ax.set_xlabel('Year')
    ax.set_ylabel('Category')
    _save(fig, '10_category_year_heatmap.png')

    print(f"\n[✓] All 10 charts saved to: {IMAGE_DIR}")


# =============================================================================
# SECTION E – BUSINESS INSIGHTS SUMMARY
# =============================================================================
def print_insights(df: pd.DataFrame, results: dict):
    print("\n" + "=" * 65)
    print("  SECTION E – KEY BUSINESS INSIGHTS")
    print("=" * 65)

    cs = results['cat_sales']
    rs = results['reg_sales']

    best_cat  = cs.index[0]
    worst_cat = cs.index[-1]
    best_reg  = rs.index[0]
    worst_reg = rs.index[-1]

    top_prod  = df.groupby('Product_Name')['Sales'].sum().idxmax()
    top_cust  = df.groupby('Customer_Name')['Sales'].sum().idxmax()

    yr = results['yearly'].set_index('Year')['Sales']
    if len(yr) >= 2:
        yrs   = sorted(yr.index)
        growth = (yr[yrs[-1]] - yr[yrs[-2]]) / yr[yrs[-2]] * 100
    else:
        growth = 0

    print(f"""
  1. 🏆  Best Performing Category  : {best_cat}
         Revenue = ₹{cs.loc[best_cat,'Sales']:,.0f}

  2. ⚠️   Weakest Category          : {worst_cat}
         Revenue = ₹{cs.loc[worst_cat,'Sales']:,.0f} → focus marketing here

  3. 🌍  Top Performing Region     : {best_reg}
         Sales   = ₹{rs.loc[best_reg,'Sales']:,.0f}

  4. 📉  Lowest Performing Region  : {worst_reg}
         Consider targeted promotions for this region.

  5. 📦  Best-selling Product      : {top_prod}

  6. 👑  Highest-Value Customer    : {top_cust}

  7. 📈  Year-on-Year Growth       : {growth:+.1f}% (latest vs prior year)

  8. 💰  Overall Profit Margin     : {results['profit_margin']:.2f}%

  9. 💳  Most Preferred Payment    : {df['Payment_Mode'].value_counts().idxmax()}

 10. 🗓️   Peak Sales Month (avg)    : {df.groupby('Month_Name')['Sales'].mean().idxmax()}
""")


# =============================================================================
# MAIN
# =============================================================================
if __name__ == '__main__':
    print("\n" + "█" * 65)
    print("  SALES DATA ANALYSIS  –  Python Script")
    print("█" * 65)

    df_raw     = load_data(DATA_PATH)
    df_clean   = clean_data(df_raw)
    eda_result = run_eda(df_clean)
    create_visualizations(df_clean, eda_result)
    print_insights(df_clean, eda_result)

    print("\n" + "█" * 65)
    print("  ANALYSIS COMPLETE  ✓")
    print("█" * 65 + "\n")
