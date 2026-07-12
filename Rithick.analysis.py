# Load, clean, summarize, and visualize the dataset
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read the file
df = pd.read_csv("train.CSV.csv", encoding="utf-8")

# Clean and engineer features
for date_col in ["Order Date", "Ship Date"]:
    df[date_col] = pd.to_datetime(df[date_col], dayfirst=True, errors="coerce")

df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Postal Code"] = pd.to_numeric(df["Postal Code"], errors="coerce")
df["Ship Delay Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Order Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()

# Summary tables
cat_sales = df.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
region_sales = df.groupby("Region", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
segment_sales = df.groupby("Segment", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
state_sales = df.groupby("State", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False).head(10)
monthly_sales = df.groupby("Order Month", as_index=False)["Sales"].sum().sort_values("Order Month")

# Print key results
print("Dataset shape")
print(df.shape)
print()
print("Sales summary")
print(df["Sales"].describe())
print()
print("Sales by category")
print(cat_sales)
print()
print("Sales by region")
print(region_sales)
print()
print("Sales by segment")
print(segment_sales)
print()
print("Top 10 states by sales")
print(state_sales)

# Visualization styling
sns.set_theme(style="whitegrid")

# Chart 1: Category, Region, Segment, Top States
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

sns.barplot(data=cat_sales, x="Category", y="Sales", ax=axes[0, 0], color="steelblue")
axes[0, 0].set_title("Sales by Category")
axes[0, 0].tick_params(axis="x", rotation=20)

sns.barplot(data=region_sales, x="Region", y="Sales", ax=axes[0, 1], color="seagreen")
axes[0, 1].set_title("Sales by Region")
axes[0, 1].tick_params(axis="x", rotation=20)

sns.barplot(data=segment_sales, x="Segment", y="Sales", ax=axes[1, 0], color="darkorange")
axes[1, 0].set_title("Sales by Segment")
axes[1, 0].tick_params(axis="x", rotation=20)

sns.barplot(data=state_sales, y="State", x="Sales", ax=axes[1, 1], color="mediumpurple")
axes[1, 1].set_title("Top 10 States by Sales")

plt.tight_layout()
plt.show()

# Chart 2: Monthly sales trend
plt.figure(figsize=(14, 5))
sns.lineplot(data=monthly_sales, x="Order Month", y="Sales", color="navy")
plt.title("Monthly Sales Trend")
plt.xlabel("Order Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Chart 3: Shipping delay distribution
plt.figure(figsize=(10, 4))
sns.histplot(df["Ship Delay Days"].dropna(), bins=20, kde=True, color="teal")
plt.title("Shipping Delay Distribution")
plt.xlabel("Days Between Order and Ship")
plt.tight_layout()
plt.show()