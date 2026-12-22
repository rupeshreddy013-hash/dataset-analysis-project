
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("project1_df.csv")

# 2. Basic information
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())

# 3. Check missing values and duplicates
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

df["Discount Name"] = df["Discount Name"].fillna("No Discount")

df = df.drop_duplicates()

# 5. Basic analysis
print("\nGender:")
print(df["Gender"].value_counts())

print("\nProduct Category:")
print(df["Product Category"].value_counts())

print("\nPurchase Method:")
print(df["Purchase Method"].value_counts())

print("\nLocation:")
print(df["Location"].value_counts())

# 6. NumPy analysis
gross = df["Gross Amount"].to_numpy()
net = df["Net Amount"].to_numpy()

print("\nGross Amount Mean:", np.mean(gross))
print("Gross Amount Maximum:", np.max(gross))
print("Gross Amount Minimum:", np.min(gross))

print("\nNet Amount Mean:", np.mean(net))
print("Net Amount Maximum:", np.max(net))
print("Net Amount Minimum:", np.min(net))

# 7. Total sales
print("\nTotal Gross Amount:",
      df["Gross Amount"].sum())

print("Total Discount:",
      df["Discount Amount (INR)"].sum())

print("Total Net Amount:",
      df["Net Amount"].sum())

# 8. Product analysis
product_sales = df.groupby(
    "Product Category"
)["Net Amount"].sum()

print("\nSales by Product:")
print(product_sales)

# 9. Gender analysis
gender_sales = df.groupby(
    "Gender"
)["Net Amount"].sum()

print("\nSales by Gender:")
print(gender_sales)

# 10. Location analysis
location_sales = df.groupby(
    "Location"
)["Net Amount"].sum()

print("\nSales by Location:")
print(location_sales)

# 11. Purchase method analysis
method_sales = df.groupby(
    "Purchase Method"
)["Net Amount"].sum()

print("\nSales by Purchase Method:")
print(method_sales)

# 12. Correlation
print("\nCorrelation:")
print(df[
    ["Discount Amount (INR)",
     "Gross Amount",
     "Net Amount"]
].corr())

# 13. Visualization - Gender
plt.figure(figsize=(6, 4))
df["Gender"].value_counts().plot(kind="bar")
plt.title("Customers by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# 14. Visualization - Product
plt.figure(figsize=(8, 4))
product_sales.plot(kind="bar")
plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Net Amount")
plt.xticks(rotation=45)
plt.show()

# 15. Visualization - Purchase Method
plt.figure(figsize=(6, 4))
df["Purchase Method"].value_counts().plot(kind="bar")
plt.title("Purchase Method")
plt.xlabel("Method")
plt.ylabel("Count")
plt.show()

# 16. Visualization - Gross Amount
plt.figure(figsize=(6, 4))
plt.hist(df["Gross Amount"], bins=20)
plt.title("Gross Amount Distribution")
plt.xlabel("Gross Amount")
plt.ylabel("Frequency")
plt.show()

# 17. Visualization - Gross vs Net
plt.figure(figsize=(6, 4))
plt.scatter(
    df["Gross Amount"],
    df["Net Amount"]
)
plt.title("Gross Amount vs Net Amount")
plt.xlabel("Gross Amount")
plt.ylabel("Net Amount")
plt.show()

# 18. Save cleaned data
df.to_csv(
    "cleaned_project1_df.csv",
    index=False
)

print("\nCleaned file saved successfully.")