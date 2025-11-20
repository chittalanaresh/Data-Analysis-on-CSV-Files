import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

print("📌 First 5 Rows of Data:")
print(df.head())

print("\n📌 Data Summary:")
print(df.describe())

print("\n📌 Columns in Dataset:")
print(df.columns)

if "Month" in df.columns and "Sales" in df.columns:
    monthly_sales = df.groupby("Month")["Sales"].sum()
    print("\n📌 Total Sales by Month:")
    print(monthly_sales)
    monthly_sales.plot(kind="bar", figsize=(8,5))
    plt.title("Total Sales by Month")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid()
    plt.show()

if "Product" in df.columns and "Sales" in df.columns:
    product_sales = df.groupby("Product")["Sales"].sum()
    print("\n📌 Total Sales by Product:")
    print(product_sales)
    product_sales.plot(kind="pie", autopct="%1.1f%%", figsize=(7,7))
    plt.title("Sales Distribution by Product")
    plt.ylabel("")
    plt.show()

if "Category" in df.columns:
    category_count = df["Category"].value_counts()
    print("\n📌 Order Count by Category:")
    print(category_count)
    category_count.plot(kind="bar", figsize=(8,5))
    plt.title("Order Count by Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.grid()
    plt.show()
