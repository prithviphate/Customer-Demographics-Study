import os
import pandas as pd
import matplotlib.pyplot as plt

# Create output folder
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv("dataset/customers.csv")

print("First 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# Remove duplicates and missing values
df = df.drop_duplicates()
df = df.dropna()

# --------------------------
# Age Distribution
# --------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Age"], bins=10)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("output/age_distribution.png")
plt.show()

# --------------------------
# Gender Distribution
# --------------------------
plt.figure(figsize=(6,6))
df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/gender_distribution.png")
plt.show()

# --------------------------
# Annual Income
# --------------------------
plt.figure(figsize=(10,5))
plt.bar(df.index, df["Annual Income (k$)"])
plt.title("Annual Income of Customers")
plt.xlabel("Customer")
plt.ylabel("Annual Income")
plt.tight_layout()
plt.savefig("output/annual_income.png")
plt.show()

print("\nAverage Age:", df["Age"].mean())
print("Average Income:", df["Annual Income (k$)"].mean())

print("\nProject Completed Successfully!")