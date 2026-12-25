import pandas as pd
import mysql.connector
from getpass import getpass

# Step 1: Load cleaned CSV
df = pd.read_csv("data/processed/nyc_311_cleaned.csv")

print("Total Rows and Columns:", df.shape)

# Step 2: Connect to MySQL
password = getpass("Enter mysql root password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="urban_pulse_nyc",
    connection_timeout=60
)

print("Mysql Connected:", connection.is_connected())

# Step 3: Create cursor
cursor = connection.cursor()

# Step 4: Handle missing values
df = df.where(pd.notna(df), None)

# Step 5: Prepare column names
columns = ", ".join(f"`{col}`" for col in df.columns)

# Step 6: Prepare placeholders
placeholders = ", ".join(["%s"] * len(df.columns))

# Step 7: Create INSERT query
insert_query = (
    f"INSERT INTO `nyc_311_requests` "
    f"({columns}) VALUES ({placeholders})"
)

# Step 8: Convert DataFrame into tuples
data = [
    tuple(None if pd.isna(value) else value for value in row)
    for row in df.itertuples(index=False, name=None)
]

# Step 9: Set batch size
batch_size = 1000
total_inserted = 0

# Step 10: Insert data batch by batch
try:
    for i in range(0, len(data), batch_size):

        batch = data[i:i + batch_size]

        cursor.executemany(insert_query, batch)

        connection.commit()

        total_inserted += cursor.rowcount

        print(
            f"Inserted {total_inserted} "
            f"out of {len(data)} records"
        )

    print("Data inserted successfully!")
    print("Total rows inserted:", total_inserted)

except mysql.connector.Error as error:

    print("Error while inserting data:", error)

    try:
        if connection.is_connected():
            connection.rollback()
    except mysql.connector.Error as rollback_error:
        print("Rollback failed:", rollback_error)

finally:

    try:
        cursor.close()
    except mysql.connector.Error:
        pass

    if connection.is_connected():
        connection.close()

    print("MySQL connection closed.")