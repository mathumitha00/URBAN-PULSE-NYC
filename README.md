# URBAN PULSE NYC
## NYC 311 Service Request Analytics

### Project Introduction

URBAN PULSE NYC is an end-to-end data analytics project
focused on analyzing 100,000 NYC 311 service requests.

The project uses Python for data collection, cleaning,
and visualization, MySQL for data storage and SQL analysis,
and Streamlit for building an interactive dashboard.

The main objective is to understand complaint patterns,
analyze service request statuses, measure resolution times,
and present meaningful insights through data visualizations.


### Problem Statement

New York City receives numerous 311 service requests
related to public services and infrastructure.

Analyzing these requests manually can be difficult
due to the large volume of data.

This project aims to analyze NYC 311 service request
data to identify complaint trends, understand
request statuses, compare complaint volumes across
boroughs, and evaluate resolution times.

The insights can help highlight service patterns
and areas that may require further attention.

### Project Objectives

The main objectives of URBAN PULSE NYC are:

1. Collect and analyze 100,000 NYC 311 service requests.

2. Clean and preprocess raw data using Python and Pandas.

3. Store structured data in a MySQL database.

4. Perform SQL analysis to identify complaint patterns.

5. Analyze service requests based on borough,
   complaint type, agency, and status.

6. Calculate and analyze complaint resolution times.

7. Create meaningful data visualizations using Python.

8. Develop an interactive Streamlit dashboard
   with filters, KPIs, and charts.

9. Enable users to download filtered data as CSV.

10. Present insights to better understand
    NYC public service request trends.


    ### Tools & Technologies Used

1. Python
   - Used for data collection, cleaning, analysis,
     and visualization.

2. Pandas
   - Used for data manipulation, preprocessing,
     and handling missing values.

3. MySQL
   - Used to store cleaned NYC 311 data
     and perform SQL queries.

4. SQL
   - Used to analyze complaint trends,
     request statuses, and resolution times.

5. Matplotlib
   - Used to create charts and visualize
     patterns in service request data.

6. Streamlit
   - Used to develop an interactive dashboard
     with KPIs, filters, charts, and CSV downloads.

7. Visual Studio Code (VS Code)
   - Used for writing, executing, and
     managing Python project files.

     ### Dataset Description

The URBAN PULSE NYC project uses a dataset containing
100,000 NYC 311 service request records.

The dataset contains information about public service
complaints reported across New York City.

Key attributes include:

1. Unique Key
   - Unique identifier for each service request.

2. Created Date
   - Date and time when the complaint was registered.

3. Closed Date
   - Date and time when the complaint was resolved.

4. Agency
   - Government agency responsible for handling
     the service request.

5. Complaint Type
   - Category of the reported complaint.

6. Status
   - Current status of the service request.

7. Borough
   - NYC borough where the complaint was reported.

8. Resolution Hours
   - Calculated time taken to resolve a complaint.

The dataset is used to analyze complaint trends,
resolution times, and service request patterns.


### Data Cleaning & Preprocessing

The NYC 311 dataset was cleaned and preprocessed
using Python and Pandas.

The following steps were performed:

1. Data Inspection
   - Examined the dataset structure, columns,
     data types, and missing values.

2. Date Conversion
   - Converted Created Date and Closed Date
     columns into datetime format.

3. Resolution Time Calculation
   - Calculated the time difference between
     Closed Date and Created Date in hours.

4. Data Quality Validation
   - Checked for missing dates and invalid
     resolution times.

5. Derived Columns
   - Created resolution_hours and data quality
     flags for further analysis.

6. Data Preparation
   - Prepared the cleaned dataset for loading
     into the MySQL database.

These preprocessing steps helped improve
data consistency and support reliable analysis.


### SQL Analysis

The cleaned NYC 311 dataset was loaded into
a MySQL database for structured data analysis.

SQL queries were used to explore service request
patterns and generate meaningful insights.

The analysis focused on:

1. Total Service Requests
   - Calculated the total number of complaints.

2. Complaint Status Analysis
   - Analyzed closed, pending, and other
     service request statuses.

3. Borough-wise Analysis
   - Compared complaint volumes across
     different NYC boroughs.

4. Complaint Type Analysis
   - Identified frequently reported
     complaint categories.

5. Agency-wise Analysis
   - Examined service requests handled
     by different agencies.

6. Resolution Time Analysis
   - Calculated average resolution times
     to understand complaint handling duration.

7. Data Quality Analysis
   - Examined missing and invalid values
     affecting resolution time calculations.

SQL analysis helped transform the cleaned
dataset into useful information for reporting
and visualization.

### Data Visualizations & Dashboard

The URBAN PULSE NYC project includes Python-based
data visualizations and an interactive Streamlit dashboard.

#### Data Visualizations

Six visualizations were developed to explore
NYC 311 service request patterns.

The visualizations help understand:

1. Complaint distribution across boroughs.
2. Frequently reported complaint types.
3. Service request status distribution.
4. Agency-wise complaint volumes.
5. Complaint resolution time patterns.
6. Overall service request trends.

#### Streamlit Dashboard

An interactive dashboard was developed using
Streamlit to present the analysis results.

Key Dashboard Features:

1. KPI Cards
   - Total Requests
   - Closed Requests
   - Pending Requests
   - Average Resolution Time

2. Interactive Filters
   - Borough
   - Status
   - Agency

3. Data Visualizations
   - Interactive charts for exploring
     service request patterns.

4. CSV Download
   - Allows users to download filtered
     service request data.

The dashboard enables users to explore
NYC 311 data and understand service
request trends through a user-friendly interface.

### Key Findings

The analysis of 100,000 NYC 311 service requests
provided the following insights:

1. Total Service Requests
   - The dataset contains 100,000 service requests.

2. Closed Requests
   - 98,156 service requests were marked as closed.

3. Pending Requests
   - 949 service requests were identified as pending.

4. Average Resolution Time
   - The dashboard reported an average resolution
     time of 824.09 hours.

5. Complaint Distribution
   - Service requests can be compared across
     different NYC boroughs and complaint types.

6. Agency Analysis
   - The dashboard enables analysis of complaint
     volumes handled by different agencies.

7. Interactive Analysis
   - Borough, status, and agency filters allow
     users to explore specific subsets of data.

These findings provide an overview of NYC 311
service request patterns and resolution performance.

### Conclusion

The URBAN PULSE NYC project successfully demonstrates
an end-to-end data analytics workflow using
100,000 NYC 311 service request records.

Python and Pandas were used for data collection,
cleaning, preprocessing, and visualization.

MySQL and SQL were used for structured data storage
and analysis.

An interactive Streamlit dashboard was developed
to present key performance indicators, complaint
patterns, resolution times, and service request trends.

The dashboard allows users to filter data by borough,
status, and agency, and download filtered results
as CSV files.

Overall, this project demonstrates how raw data
can be transformed into meaningful insights
through data cleaning, SQL analysis, visualization,
and interactive dashboard development.


## How to Run the Project

### 1. Download the Repository
Download the project from GitHub and extract the ZIP file.

### 2. Install Required Libraries
Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
```

### 3. Dataset
The project analyzes 100,000 NYC 311 service requests.

A sample dataset containing 1,000 records is available at:

`data/processed/nyc_311_sample.csv`

The full cleaned dataset is not included in the repository due to its size.

### 4. Run the Streamlit Dashboard

```bash
python -m streamlit run dashboard.py
```

The dashboard will open in your browser.

### 5. Explore the Dashboard
- View key performance indicators.
- Filter complaints by borough, status, and agency.
- Explore complaint trends and visualizations.
- Download filtered data as CSV.
