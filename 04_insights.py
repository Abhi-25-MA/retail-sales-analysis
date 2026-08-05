import pandas as pd

df = pd.read_csv("retail_sales_cleaned.csv", parse_dates=["OrderDate"])

# 1. Revenue by category (with % share)
cat_sales = df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False)
cat_pct = (cat_sales / cat_sales.sum() * 100).round(1)
print("Revenue by Category:\n", cat_sales, "\n")
print("% Share:\n", cat_pct, "\n")

# 2. Orders by category (to compare against revenue share)
cat_orders = df["Category"].value_counts()
print("Orders by Category:\n", cat_orders, "\n")

# 3. Best month
monthly = df.groupby(df["OrderDate"].dt.to_period("M"))["TotalSales"].sum()
print("Best month:", monthly.idxmax(), "-> ₹", round(monthly.max(), 2), "\n")
print("Worst month:", monthly.idxmin(), "-> ₹", round(monthly.min(), 2), "\n")

# 4. Best region and city
region_sales = df.groupby("Region")["TotalSales"].sum().sort_values(ascending=False)
print("Revenue by Region:\n", region_sales, "\n")

city_sales = df.groupby("City")["TotalSales"].sum().sort_values(ascending=False).head(3)
print("Top 3 Cities:\n", city_sales, "\n")

# 5. Payment mode
payment_pct = (df["PaymentMode"].value_counts(normalize=True) * 100).round(1)
print("Payment Mode %:\n", payment_pct, "\n")

# 6. Discount vs quantity correlation
correlation = df["DiscountPct"].corr(df["Quantity"])
print("Correlation between Discount% and Quantity:", round(correlation, 3))