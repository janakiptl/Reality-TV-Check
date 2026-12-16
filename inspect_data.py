import sqlite3
import pandas as pd
connection = sqlite3.connect("database/realitycheck.db")


df = pd.read_sql_query( "SELECT * FROM raw_contestants", connection)


print("DATASET OVERVIEW")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("\nCOLUMN INFORMATION")

columns = pd.read_sql_query( "PRAGMA table_info(raw_contestants)", connection)

for _, column in columns.iterrows():
    print(
        f"{column['name']} | "
        f"SQL type: {column['type']} | "
        f"Not null: {column['notnull']}"
    )

# Identify missing values
print("\nMISSING VALUES")

missing = df.isnull().sum()

for column, count in missing.items():
    if count > 0:
        print(f"{column}: {count} missing values")

#season distribution
print("\nSEASON DISTRIBUTION")

print(
    df.groupby("season_code")
      .size()
      .to_string()
)

connection.close()