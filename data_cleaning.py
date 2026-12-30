import pandas as pd

# Load the original dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

# Create a working copy
df_clean = df.copy()

print("Original rows:", len(df))
print("Working copy rows:", len(df_clean))

# Remove duplicate rows
df_clean = df_clean.drop_duplicates()

print("Rows after duplicate removal:", len(df_clean))

# Validate duplicate removal
remaining_duplicates = df_clean.duplicated().sum()

print("Remaining duplicates:", remaining_duplicates)

assert remaining_duplicates == 0

# Check missing values
print("Missing values after duplicate removal:")
print(df_clean.isna().sum())

# Create customer ID flag
df_clean["HasCustomerID"] = df_clean["CustomerID"].notna()

print(df_clean["HasCustomerID"].value_counts())

# Handle missing product descriptions
df_clean["DescriptionForReporting"] = df_clean["Description"].fillna("Unknown")

print("Missing reporting descriptions:", df_clean["DescriptionForReporting"].isna().sum())

# Create transaction flags
df_clean["IsCancellation"] = df_clean["InvoiceNo"].astype(str).str.startswith("C")

df_clean["IsNegativeQuantity"] = df_clean["Quantity"] < 0

print("Cancellation records:", df_clean["IsCancellation"].sum())

print("Negative quantity records:", df_clean["IsNegativeQuantity"].sum())
# Classify transactions
df_clean["TransactionType"] = "Review"

df_clean.loc[df_clean["IsCancellation"], "TransactionType"] = "Cancellation"

other_negative_mask = ~df_clean["IsCancellation"] & df_clean["IsNegativeQuantity"]

df_clean.loc[other_negative_mask, "TransactionType"] = "Other negative quantity"

sales_mask = (
    ~df_clean["IsCancellation"]
    & (df_clean["Quantity"] > 0)
    & (df_clean["UnitPrice"] > 0)
)

df_clean.loc[sales_mask, "TransactionType"] = "Sales candidate"

print("Transaction types:")
print(df_clean["TransactionType"].value_counts())
review_records = df_clean[df_clean["TransactionType"] == "Review"]

print("Review records:", len(review_records))

print("Zero prices:", (review_records["UnitPrice"] == 0).sum())

print("Negative prices:", (review_records["UnitPrice"] < 0).sum())

print("Zero quantities:", (review_records["Quantity"] == 0).sum())
# Harmonize country labels
country_mapping = {
    "EIRE": "Ireland",
    "RSA": "South Africa",
    "USA": "United States"
}

df_clean["CountryStandardized"] = df_clean["Country"].replace(country_mapping)

print("Standardized country labels:")
print(df_clean["CountryStandardized"].unique())
# Standardize data types
df_clean["InvoiceNo"] = df_clean["InvoiceNo"].astype("string")
df_clean["StockCode"] = df_clean["StockCode"].astype("string")
df_clean["CustomerID"] = df_clean["CustomerID"].astype("Int64")

print("Standardized data types:")
print(df_clean.dtypes)
# Final validation checks
assert len(df_clean) == len(df) - df.duplicated().sum()

assert df_clean["TransactionType"].notna().all()

assert df_clean["CountryStandardized"].notna().all()

assert df_clean["DescriptionForReporting"].notna().all()

print("Final duplicate count:", df_clean.duplicated().sum())

print("Final dataset shape:", df_clean.shape)

print("Validation checks passed.")
# Export cleaned dataset
df_clean.to_csv("data/processed/online_retail_cleaned.csv", index=False)

print("Cleaned dataset successfully saved.")
# Create cleaning summary
cleaning_summary = pd.DataFrame({
    "Metric": ["Total rows", "Duplicate rows", "Missing customer IDs"],
    "Before": [
        len(df),
        df.duplicated().sum(),
        df["CustomerID"].isna().sum()
    ],
    "After": [
        len(df_clean),
        df_clean.duplicated().sum(),
        df_clean["CustomerID"].isna().sum()
    ]
})

print(cleaning_summary)

cleaning_summary.to_csv("reports/cleaning_summary.csv", index=False)

df_clean["TransactionType"].value_counts().to_csv("reports/transaction_distribution.csv")