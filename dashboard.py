# URBAN PULSE NYC - Analytics Dashboard

import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="URBAN PULSE NYC",
    page_icon="🏙️",
    layout="wide"
)

# Dashboard title
st.title("🏙️ URBAN PULSE NYC")
st.write("NYC 311 Service Request Analytics Dashboard")
st.divider()


# Load cleaned dataset
@st.cache_data
def load_data():
    data = pd.read_csv("data/processed/nyc_311_sample.csv")

    data["created_date"] = pd.to_datetime(
        data["created_date"], errors="coerce"
    )

    data["resolution_hours"] = pd.to_numeric(
        data["resolution_hours"], errors="coerce"
    )

    return data


df = load_data()


# Sidebar filters
st.sidebar.header("Filters")

borough = st.sidebar.selectbox(
    "Borough",
    ["All"] + sorted(df["borough"].dropna().unique().tolist())
)

status = st.sidebar.selectbox(
    "Status",
    ["All"] + sorted(df["status"].dropna().unique().tolist())
)

agency = st.sidebar.selectbox(
    "Agency",
    ["All"] + sorted(df["agency"].dropna().unique().tolist())
)


# Apply filters
filtered_df = df.copy()

if borough != "All":
    filtered_df = filtered_df[filtered_df["borough"] == borough]

if status != "All":
    filtered_df = filtered_df[filtered_df["status"] == status]

if agency != "All":
    filtered_df = filtered_df[filtered_df["agency"] == agency]


# KPI calculations
total = len(filtered_df)

closed = (filtered_df["status"] == "Closed").sum()

pending = (filtered_df["status"] == "Pending").sum()

avg_hours = filtered_df["resolution_hours"].dropna().mean()


# KPI cards
st.header("Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Requests", f"{total:,}")
col2.metric("Closed Requests", f"{closed:,}")
col3.metric("Pending Requests", f"{pending:,}")

col4.metric(
    "Avg Resolution (Hours)",
    f"{avg_hours:,.2f}" if pd.notna(avg_hours) else "N/A"
)

st.divider()


# Complaint analysis
st.header("Complaint Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Complaints")
    complaints = filtered_df["complaint_type"].value_counts().head(10)
    st.bar_chart(complaints)

with col2:
    st.subheader("Status Distribution")
    status_counts = filtered_df["status"].value_counts()
    st.bar_chart(status_counts)


# Location and agency analysis
st.header("Location & Agency Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Borough-wise Requests")
    borough_counts = filtered_df["borough"].value_counts()
    st.bar_chart(borough_counts)

with col2:
    st.subheader("Top 10 Agencies")
    agency_counts = filtered_df["agency"].value_counts().head(10)
    st.bar_chart(agency_counts)


# Monthly trend
st.header("Monthly Service Request Trend")

monthly = (
    filtered_df.dropna(subset=["created_date"])
    .set_index("created_date")
    .resample("MS")
    .size()
)

st.line_chart(monthly)


# Resolution time analysis
st.header("Resolution Time Analysis")

valid_df = filtered_df[
    filtered_df["resolution_hours"].notna()
    & (filtered_df["resolution_hours"] >= 0)
]

resolution = (
    valid_df.groupby("complaint_type")["resolution_hours"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(resolution)


# Data explorer
st.header("Explore Dataset")

st.write(f"Showing {total:,} filtered records")

st.dataframe(
    filtered_df.head(100),
    use_container_width=True
)


# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Data",
    data=csv,
    file_name="urban_pulse_nyc.csv",
    mime="text/csv"
)


# Footer
st.divider()

st.caption("URBAN PULSE NYC | NYC 311 Data Analytics Project")
