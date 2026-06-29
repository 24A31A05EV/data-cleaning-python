import pandas as pd

# Read the dataset
df = pd.read_csv("data/messy_sales_data.csv")

print("========== BEFORE CLEANING ==========")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())
df["city"] = df["city"].fillna("Unknown")

# Standardize city names
df["city"] = df["city"].str.title()

print("\n========== AFTER CLEANING ==========")
print(df)

# Save cleaned data
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\n✅ Cleaning completed successfully!")
  
  
  
  
  