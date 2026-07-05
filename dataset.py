import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("online_retail.csv", encoding='latin1')

# Remove missing values
df = df.dropna(subset=['Description','Quantity','UnitPrice','InvoiceDate'])

# Convert date column
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Create Revenue column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Remove cancelled orders and negative quantities
df = df[df['Quantity'] > 0]

# -----------------------------
# 1. Revenue Trend by Month
# -----------------------------
df['Month'] = df['InvoiceDate'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Revenue'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# -----------------------------
# 2. Top 10 Selling Products
# -----------------------------
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_products.plot(kind='bar')
plt.title("Top 10 Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.show()

# -----------------------------
# 3. Top Revenue Products
# -----------------------------
top_revenue = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_revenue.plot(kind='bar')
plt.title("Top Revenue Generating Products")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()

# -----------------------------
# 4. Country-wise Revenue
# -----------------------------
country_sales = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
country_sales.plot(kind='bar')
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.show()

# -----------------------------
# Summary
# -----------------------------
print("\nTotal Revenue:", df['Revenue'].sum())

print("\nTop Selling Products:")
print(top_products)

print("\nTop Revenue Countries:")
print(country_sales)