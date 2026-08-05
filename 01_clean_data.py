import pandas as pd

df = pd.read_csv("retail_sales_raw.csv")
print("Original shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Fix category casing
df["Category"] = df["Category"].str.strip().str.title()

# Fix mixed date formats
df["OrderDate"] = pd.to_datetime(df["OrderDate"], format="mixed", dayfirst=True)

# Handle missing values
df["CustomerAge"] = df["CustomerAge"].fillna(df["CustomerAge"].median())
df["PaymentMode"] = df["PaymentMode"].fillna(df["PaymentMode"].mode()[0])
df["DiscountPct"] = df["DiscountPct"].fillna(0)
df["City"] = df["City"].fillna("Unknown")

# Remove invalid rows
df = df[df["Quantity"] > 0]

# Feature engineering
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month_name()
df["MonthNum"] = df["OrderDate"].dt.month
df["Weekday"] = df["OrderDate"].dt.day_name()

df.to_csv("retail_sales_cleaned.csv", index=False)
print("Cleaned shape:", df.shape)
print(df.head())