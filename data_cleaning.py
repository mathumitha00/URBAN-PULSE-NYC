import pandas as pd

# Load the raw NYC 311 dataset
df = pd.read_csv("data/raw/nyc_311_100k_raw.csv")

# Assess dataset structure, missing values, and duplicate complaint IDs
print("Dataset Shape (Rows, Columns):", df.shape)
print("Missing Values by Column:", df.isnull().sum())
print("Top 10 Columns with Missing Values:", df.isnull().sum().sort_values(ascending=False).head(10))
print("Duplicate Complaint IDs:", df.duplicated(subset=["unique_key"]).sum())

# Convert date columns to datetime format for accurate time calculations
df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
df["closed_date"] = pd.to_datetime(df["closed_date"], errors="coerce")
df["resolution_action_updated_date"] = pd.to_datetime(
    df["resolution_action_updated_date"], errors="coerce"
)

# Validate date conversions and identify missing date values
print("Date Column Data Types:", df[["created_date", "closed_date", "resolution_action_updated_date"]].dtypes)
print("Missing Created Dates:", df["created_date"].isna().sum())
print("Missing Closed Dates:", df["closed_date"].isna().sum())

# Investigate complaints with missing closing dates
print("Statuses of Complaints with Missing Closing Dates:")
print(df.loc[df["closed_date"].isna(), "status"].value_counts())

# Identify closed complaints that do not have a recorded closing date
print("Closed Complaints with Missing Closing Dates:")
print(df.loc[
    (df["status"] == "Closed") & (df["closed_date"].isna()),
    ["unique_key", "status", "created_date", "closed_date"]
])

# Calculate complaint resolution time in hours
df["resolution_hours"] = (
    (df["closed_date"] - df["created_date"]).dt.total_seconds() / 3600
)

# Review calculated resolution times and summary statistics
print("Sample Resolution Times:")
print(df[["created_date", "closed_date", "resolution_hours"]].head())
print("Initial Resolution Statistics:", df["resolution_hours"].describe())

# Identify negative resolution times caused by inconsistent dates
print("Negative Resolution Times:", (df["resolution_hours"] < 0).sum())
print(df.loc[
    df["resolution_hours"] < 0,
    ["unique_key", "created_date", "closed_date", "resolution_hours"]
].head())

# Exclude invalid negative resolution times without deleting complaint records
df.loc[df["resolution_hours"] < 0, "resolution_hours"] = float("nan")

# Verify that negative resolution times have been excluded
print("Remaining Negative Resolution Times:", (df["resolution_hours"] < 0).sum())
print("Cleaned Resolution Statistics:", df["resolution_hours"].describe())

# Investigate complaints with unusually long resolution times
print("Top 5 Longest Resolution Times:")
print(df.nlargest(5, "resolution_hours")[
    ["unique_key", "created_date", "closed_date", "resolution_hours"]
])

# Review details of the complaint with the longest resolution time
print("Longest Resolution Time Complaint Details:")
print(df.loc[
    df["unique_key"] == 45358313,
    ["unique_key", "complaint_type", "agency", "status",
     "created_date", "closed_date", "resolution_hours"]
])

print("Complaints taking more than 1 year:", 
      (df["resolution_hours"] > 8760).sum())
print(
    df.loc[df["resolution_hours"] > 8760,
           "complaint_type"].value_counts().head(10)
)
print(
    df.loc[df["resolution_hours"] > 8760,
           "closed_date"].dt.year.value_counts().sort_index()
)
print(
    df.loc[df["resolution_hours"] > 8760,
           "status"].value_counts()
)
df["long_resolution_flag"] = df["resolution_hours"] > 8760
print("Long Resolution Flag Counts:", df["long_resolution_flag"].value_counts())
print("Missing Resolution Hours:", df["resolution_hours"].isna().sum())
print(
    df.loc[df["resolution_hours"].isna(),
           ["created_date", "closed_date", "status"]
           ].isna().sum()
)
print(
    df.loc[df["closed_date"].isna(),
           "status"
           ].value_counts()
)
print(
    df.loc[(df["status"] == "Closed" ) &
   ( df["closed_date"].isna()),
   ["unique_key", "status", "created_date", "closed_date"]]
)
df["closed_date_missing_flag"] = (
   ( df["status"] == "Closed") &
   (df["closed_date"].isna())
)
print(
    "Closed Date Missing Flag Counts:",
    df["closed_date_missing_flag"].value_counts()
)
df.to_csv("data/processed/nyc_311_cleaned.csv", index=False)

print("Cleaned Dataset Shape:", df.shape)
print("Cleaned Dataset Columns:", df.columns.tolist())