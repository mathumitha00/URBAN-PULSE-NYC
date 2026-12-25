import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/nyc_311_cleaned.csv")
print(df.shape)

top_complaints = df["complaint_type"].value_counts().head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_complaints.values, y=top_complaints.index)

plt.title("Top 10 Complaint Types in NYC")
plt.xlabel("Number of Complaints")
plt.ylabel("Complaint Type")

plt.tight_layout()
plt.savefig("top_10_complaints.png", dpi=300, bbox_inches="tight")
plt.show()

# Chart 2: Complaints by Borough

borough_counts = df["borough"].value_counts()

plt.figure(figsize=(10, 6))
sns.barplot(x=borough_counts.index, y=borough_counts.values)

plt.title("Complaints by Borough")
plt.xlabel("Borough")
plt.ylabel("Number of Complaints")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("complaints_by_borough.png", dpi=300, bbox_inches="tight")
plt.show()

# Chart 3: Complaint Status Distribution

status_counts = df["status"].value_counts()

plt.figure(figsize=(10, 7))

plt.pie(
    status_counts.values,
    autopct=lambda pct: f"{pct:.1f}%" if pct >= 2 else "",
    startangle=90
)

plt.title("Complaint Status Distribution")

plt.legend(
    status_counts.index,
    title="Complaint Status",
    loc="center left",
    bbox_to_anchor=(1, 0.5)
)

plt.tight_layout()
plt.savefig("complaint_status.png", dpi=300, bbox_inches="tight")
plt.show()


# Chart 4: Top 10 Agencies

agency_counts = df["agency"].value_counts().head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=agency_counts.index,
    y=agency_counts.values
)

plt.title("Top 10 Agencies by Complaint Count")
plt.xlabel("Agency")
plt.ylabel("Number of Complaints")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_10_agencies.png", dpi=300, bbox_inches="tight")
plt.show()


# Chart 5: Monthly Complaint Trends

df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")

monthly_counts = (
    df.dropna(subset=["created_date"])
    .groupby(df["created_date"].dt.to_period("M"))
    .size()
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_counts.index.astype(str),
    monthly_counts.values,
    marker="o"
)

plt.title("Monthly Complaint Trends")
plt.xlabel("Month")
plt.ylabel("Number of Complaints")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_complaint_trends.png", dpi=300, bbox_inches="tight")
plt.show()


# Chart 6: Yearly Complaint Trends

yearly_counts = df["created_date"].dt.year.value_counts().sort_index()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=yearly_counts.index.astype(str),
    y=yearly_counts.values
)

plt.title("Yearly Complaint Trends")
plt.xlabel("Year")
plt.ylabel("Number of Complaints")

plt.tight_layout()

plt.savefig("yearly_complaint_trends.png", dpi=300, bbox_inches="tight")
plt.show()