import pandas as pd

df = pd.read_excel("data/raw/Online Retail.xlsx")

print("Dataset shape:", df.shape)
print("Unique invoices:", df["InvoiceNo"].nunique())
print("Unique countries:", df["Country"].nunique())
print("Missing customer IDs:", df["CustomerID"].isna().sum())
missing_count = df["CustomerID"].isna().sum()
total_rows = len(df)
missing_rate = (missing_count / total_rows) * 100
print("Missing rate:", round(missing_rate, 2), "%")