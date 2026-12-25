import requests
import pandas as pd
from pathlib import Path

# Official NYC Open Data API
url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"


# Download 1000 records for initial testing
params = {
    "$limit": 1000
}
response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

# Convert JSON data into a DataFrame
df = pd.DataFrame(response.json())

# Save original data
output = Path("data/raw/nyc_311_raw.csv")
df.to_csv(output, index=False)

print("Data collection successful!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Saved to:", output)