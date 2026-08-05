# 📊 Retail Sales Analysis Dashboard

An end-to-end data analysis project that takes messy, real-world-style retail sales data from raw CSV to a live, interactive dashboard — covering data cleaning, exploratory analysis, and visualization.

🔗 **Live Demo:** https://retail-sales-analysis-dmjeqdvkruvf67r3smq4rw.streamlit.app/

---

## 📌 Overview

This project simulates a real business scenario: a retail company's raw sales export contains missing values, duplicate records, inconsistent date formats, and inconsistent text entries. The goal was to clean this data, extract meaningful business insights, and present them through an interactive dashboard that non-technical stakeholders could use.

---

## 🎯 Objectives

- Clean and prepare a messy, real-world-style dataset for analysis
- Answer key business questions: revenue trends, top-performing products/regions, customer payment behavior
- Build clear, interactive visualizations that make insights easy to explore
- Deploy the dashboard so it's accessible via a public link

---

## 🗂️ Dataset

A retail sales dataset of 3,000+ orders including order date, product category, region, quantity, pricing, discounts, and payment mode.

**Data quality issues handled:**
- Missing values across multiple columns
- Duplicate order records
- Inconsistent date formats (`YYYY-MM-DD`, `DD/MM/YYYY`, `DD-Mon-YYYY`)
- Inconsistent text casing (e.g., `ELECTRONICS`, `electronics`, `Electronics`)
- Invalid data entries (negative quantities)

---

## 🧹 Data Cleaning

- Removed duplicate rows
- Standardized category text casing
- Parsed mixed date formats into a consistent datetime type
- Imputed missing values using column-appropriate strategies (median for age, mode for payment method, 0 for missing discounts)
- Removed invalid records (negative quantities)
- Engineered new features: `Year`, `Month`, `Weekday` from order date

---

## 📈 Key Insights

## Key Insights

- **Electronics dominated revenue**, contributing ₹4.99 crore (82.1% of total revenue) from just 639 orders (23% of total volume) — indicating revenue is driven by high unit prices rather than order count.
- **Sales showed strong seasonal variation**, peaking in April 2023 (₹39.3 lakhs) and dropping to a low in June 2024 (₹12.3 lakhs) — a 3x swing suggesting uneven demand across the year.
- **Regional performance was fairly balanced**, with North leading marginally (₹1.59 crore) ahead of South, East, and West (all within ₹1.4-1.6 crore) — no single region dominates.
- **Delhi, Bangalore, and Patna were the top revenue-generating cities**, each contributing ₹53-55 lakhs.
- **Cash on Delivery was the most-used payment method** (25% of orders), with the remaining four methods fairly evenly split between 17.5-19.5%.
- **Discount percentage showed no meaningful relationship with quantity ordered** (r = 0.023), suggesting bigger discounts do not reliably drive higher purchase volumes.streamlit run yourscript.py

---

## 🖥️ Dashboard Features

- **Dynamic filters** — filter by region, category, and date range
- **Headline metrics** — total revenue, total orders, average order value
- **Monthly sales trend** — interactive line chart
- **Category & regional breakdown** — bar and pie charts
- **Top 10 best-selling products**
- **Payment mode distribution**
- **Raw data explorer** — sortable, filterable table of the underlying data

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python |
| Data Handling | Pandas, NumPy |
| Static Visualization | Matplotlib, Seaborn |
| Interactive Visualization | Plotly |
| Dashboard | Streamlit |
| Deployment | Streamlit Community Cloud |

---

## 📁 Project Structure
retail-sales-analysis/
│
├── retail_sales_raw.csv # Original raw dataset
├── retail_sales_cleaned.csv # Cleaned dataset
├── 01_clean_data.py # Data cleaning script
├── 02_eda.py # Exploratory data analysis + static charts
├── 03_dashboard.py # Streamlit interactive dashboard
├── requirements.txt # Python dependencies
└── README.md
---

## ▶️ How to Run Locally

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/retail-sales-analysis.git
cd retail-sales-analysis

# Install dependencies
pip install -r requirements.txt

# Run the cleaning and EDA scripts (optional, cleaned CSV already included)
python 01_clean_data.py
python 02_eda.py

# Launch the dashboard
streamlit run 03_dashboard.py
```

---

## 🚀 Future Improvements

- Add year-over-year comparison view
- Add customer segmentation analysis (RFM)
- Add forecasting for next-quarter sales trend
- Connect to a live database instead of a static CSV

---

## 👩‍💻 Author

**Abhinaya M A**
