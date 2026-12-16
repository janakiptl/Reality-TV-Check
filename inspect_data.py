import sqlite3
import pandas as pd

# Connect to existing database
connection = sqlite3.connect("database/realitycheck.db")

# Load original dataset from SQLite
df = pd.read_sql_query(
    "SELECT * FROM raw_contestants",
    connection
)

# 1. Dataset overview
print("DATASET OVERVIEW")
print("----------------")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# 2. Inspect SQL column definitions
print("\nCOLUMN INFORMATION")
print("------------------")

columns = pd.read_sql_query(
    "PRAGMA table_info(raw_contestants)",
    connection
)

for _, column in columns.iterrows():
    print(
        f"{column['name']} | "
        f"SQL type: {column['type']} | "
        f"Not null: {column['notnull']}"
    )

# 3. Identify missing values
print("\nMISSING VALUES")
print("--------------")

missing = df.isnull().sum()

for column, count in missing.items():
    if count > 0:
        print(f"{column}: {count} missing values")

# 4. Inspect season distribution
print("\nSEASON DISTRIBUTION")
print("-------------------")

print(
    df.groupby("season_code")
      .size()
      .to_string()
)

connection.close()