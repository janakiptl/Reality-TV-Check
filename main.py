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


connection.close()