import pandas as pd

df = pd.read_excel("data/raw/Online Retail.xlsx")

print("Missing values by column:")
print(df.isna().sum())

missing_counts = df.isna().sum()

missing_percentages = (missing_counts / len(df)) * 100

print("Missing percentages:")
print(missing_percentages.round(2))

missing_report = pd.DataFrame({
    "Missing Count": missing_counts,
    "Missing Percentage": missing_percentages.round(2)
})

print(missing_report)

duplicate_count = df.duplicated().sum()

print("Duplicate rows:", duplicate_count)

duplicates = df[df.duplicated(keep=False)]

print(duplicates.head(10))
negative_quantities = (df["Quantity"] < 0).sum()
zero_quantities = (df["Quantity"] == 0).sum()

negative_prices = (df["UnitPrice"] < 0).sum()
zero_prices = (df["UnitPrice"] == 0).sum()

print("Negative quantities:", negative_quantities)
print("Zero quantities:", zero_quantities)
print("Negative prices:", negative_prices)
print("Zero prices:", zero_prices)

cancellation_mask = df["InvoiceNo"].astype(str).str.startswith("C")

print("Cancellation records:", cancellation_mask.sum())

negative_mask = df["Quantity"] < 0

print("Negative quantities with cancellation:",
      (negative_mask & cancellation_mask).sum())

other_negative = df[negative_mask & ~cancellation_mask]

print("Other negative records:", len(other_negative))

print(other_negative.head(10).to_string(index=False))

print("Other negative records with zero price:",
      (other_negative["UnitPrice"] == 0).sum())

print("Other negative records without customer:",
      other_negative["CustomerID"].isna().sum())

print("Most common descriptions:")
print(other_negative["Description"].value_counts(dropna=False).head(15))

country_counts = df["Country"].value_counts()

print("Top 10 markets by record count:")
print(country_counts.head(10))

print("Country labels:")
print(df["Country"].unique())

print("Descriptive statistics:")

print(df[["Quantity", "UnitPrice"]].describe().round(2))

print("Extreme quantities:")
print(df[df["Quantity"].abs() == df["Quantity"].abs().max()].to_string(index=False))

print("Highest unit prices:")
print(df.nlargest(3, "UnitPrice").to_string(index=False))

quality_summary = pd.DataFrame({
    "Metric": [
        "Total rows",
        "Duplicate rows",
        "Negative quantities",
        "Zero quantities",
        "Negative prices",
        "Zero prices",
        "Cancellation records",
        "Other negative records"
    ],
    "Count": [
        len(df),
        duplicate_count,
        negative_quantities,
        zero_quantities,
        negative_prices,
        zero_prices,
        cancellation_mask.sum(),
        len(other_negative)
    ]
})

quality_summary["Percentage"] = (
    quality_summary["Count"] / len(df) * 100
).round(2)
missing_report.to_csv("reports/missing_values.csv")

quality_summary.to_csv("reports/data_quality_summary.csv", index=False)

country_counts.to_csv("reports/country_distribution.csv")

print("Reports successfully generated.")