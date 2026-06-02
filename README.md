# ☕ Brew & Beans Coffee Shop Sales Analysis

## 📌 Project Overview
This project simulates a real-world data analysis task for a coffee shop chain with 3 locations. The manager provided a messy POS export and needed actionable insights within a week. I cleaned the data, answered business questions, and delivered recommendations for promotions, staffing, and data quality improvements.

**Role:** Data Analyst  
**Tools:** Python (Pandas, Matplotlib, Seaborn)  
**Time to complete:** ~2 hours  
**Dataset size:** 1,020 rows (after cleaning: ~950 rows)

---

## 📁 Files in This Repository
<img width="779" height="290" alt="image" src="https://github.com/user-attachments/assets/a03fcdf3-9fb5-4a28-aac1-83a619268a64" />

---

## 🔍 Problem Statement
The coffee shop manager needed answers to:
1. Which product sells best by quantity?
2. What are the peak hours for transactions?
3. What is the average order value?
4. Which store location performs best?
5. Is the data trustworthy for decision-making?

---

## 🧹 Data Quality Issues Found & Fixed
| Issue | Count | Fix Applied |
|-------|-------|-------------|
| Duplicate rows | 20 | Removed duplicates |
| Negative quantities | 37 | Converted to absolute values |
| Wild prices (<$1 or >$20) | 28 | Replaced with product median price |
| Missing customer IDs | 60 | Filled with 'Unknown' |

**Total data quality impact:** 145 transactions (14.5% of raw data) had at least one issue before cleaning.

---

## 📊 Key Insights

| Question | Answer |
|----------|--------|
| Best-selling product (units) | **Latte** (438 units) |
| Peak hours | 4 PM, 5 PM, 7 PM |
| Average order value | **$8.03** |
| Highest-performing store | **Downtown** ($8.40 avg per transaction) |

### Visualizations
1. **Top Products by Revenue** – Latte and Mocha drive most revenue  
2. **Hourly Transaction Trends** – Afternoon/evening rush (4-7 PM)  
3. **Store × Hour Heatmap** – Downtown sees heaviest traffic at 5 PM

*See `/visualizations` folder for all plots.*

---

## 💡 Recommendations

1. **Promotion**  
   Feature **Latte** in next week's campaign (already the top seller by units).

2. **Staffing**  
   Add 1 extra staff member at **Downtown** store during **4-7 PM** (peak hours).

3. **Data System Improvements**  
   Implement input validation to prevent negative quantities and wild prices at POS.

---

## ⚠️ Limitations

- 40% of customer IDs were missing → cannot track repeat purchase behavior
- No cost data → profit margins unknown
- Only 7 days of data → may miss weekly or seasonal patterns

---

## 🛠️ How to Reproduce This Analysis

### Prerequisites
- Python 3.8+
- Pandas, Matplotlib, Seaborn

### Steps
```bash
# 1. Clone the repository
git clone https://github.com/yourusername/data_analyst_journey.git

# 2. Navigate to project folder
cd data_analyst_journey/project1_coffee_shop

# 3. Run the Jupyter notebook
jupyter notebook project1_analysis.ipynb

valid_prices = df[(df['price'] >= 1) & (df['price'] <= 20)]
median_price_per_product = valid_prices.groupby('product_name')['price'].median()
df.loc[wild_prices, 'price'] = df.loc[wild_prices, 'product_name'].map(median_price_per_product)
df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
peak_hours = df.groupby('hour').size().sort_values(ascending=False).head(3)
Skills Demonstrated
Data cleaning (duplicates, outliers, missing values)

Exploratory Data Analysis (EDA)

Business metric calculation (AOV, peak hours, store performance)

Data visualization (bar charts, line plots, heatmaps)

Stakeholder communication (executive summary)
