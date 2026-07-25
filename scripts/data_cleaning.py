import pandas as pd

# Read the CSV file
customers_df = pd.read_csv("data/customers.csv")

# -------------------------------
# DATA INSPECTION
# -------------------------------

print("=" * 50)
print("FIRST 5 ROWS")
print("=" * 50)
print(customers_df.head())

print("\n" + "=" * 50)
print("DATASET INFORMATION")
print("=" * 50)
customers_df.info()

print("\n" + "=" * 50)
print("MISSING VALUES")
print("=" * 50)
print(customers_df.isnull().sum())

print("\n" + "=" * 50)
print("TOTAL ROWS BEFORE CLEANING")
print("=" * 50)
print(len(customers_df))


# -------------------------------
# REMOVE DUPLICATE CUSTOMERS
# -------------------------------

customers_df.drop_duplicates(
    subset=["customer_name", "phone", "email"],
    inplace=True
)

print("\n" + "=" * 50)
print("TOTAL ROWS AFTER REMOVING DUPLICATES")
print("=" * 50)
print(len(customers_df))


# -------------------------------
# STANDARDIZE TEXT COLUMNS
# -------------------------------

customers_df["customer_name"] = customers_df["customer_name"].str.strip().str.title()

customers_df["city"] = customers_df["city"].str.strip().str.title()


# -------------------------------
# HANDLE MISSING VALUES
# -------------------------------

customers_df["city"] = customers_df["city"].fillna("Unknown")

customers_df["email"] = customers_df["email"].fillna("Not Available")

customers_df["phone"] = customers_df["phone"].fillna("Not Available")


# -------------------------------
# SHOW CLEANED DATA
# -------------------------------

print("\n" + "=" * 50)
print("CLEANED DATA")
print("=" * 50)
print(customers_df)


# -------------------------------
# SAVE CLEANED DATA
# -------------------------------

customers_df.to_csv(
    "data/cleaned_customers.csv",
    index=False
)

print("\nCleaning Completed Successfully!")
print("Cleaned file saved as: data/cleaned_customers.csv")