import pandas as pd

df = pd.read_csv("data/raw/nyc_311_raw.csv", low_memory=False)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum().to_string())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nData Types:")
print(df.dtypes.to_string())


print("\nComplaint Status:")
print(df["status"].value_counts(dropna=False))

print("\nMissing Closed Date by Status:")
print(
    df.groupby("status", dropna=False)["closed_date"]
    .apply(lambda x: x.isna().sum())
)

print("\nDuplicate Complaint IDs:")
print(df["unique_key"].duplicated().sum())