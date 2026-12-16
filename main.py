import pandas as pd
import sqlite3

# Load the original CSV
df = pd.read_csv("data/raw/big_brother_data.csv")

# Connect to SQLite database
connection = sqlite3.connect("database/realitycheck.db")

# Load dataset into a SQL table
df.to_sql(
    "raw_contestants",
    connection,
    if_exists="replace",
    index=False
)

print("Dataset successfully loaded into SQLite!")

# Check how many records were loaded
query = """
SELECT COUNT(*) AS total_records
FROM raw_contestants;
"""

result = pd.read_sql_query(query, connection)

print("\nDatabase record count:")
print(result)

# Check records by season
query = """
SELECT
    season_code,
    COUNT(*) AS contestant_count
FROM raw_contestants
GROUP BY season_code
ORDER BY season_code;
"""

result = pd.read_sql_query(query, connection)

print("\nContestants by season:")
print(result)

connection.close()