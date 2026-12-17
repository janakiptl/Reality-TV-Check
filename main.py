import pandas as pd
import sqlite3

#original dataset
raw_df = pd.read_csv("data/raw/big_brother_data.csv")
#test dataset
test_df = pd.read_csv("data/Testing/reality_tv_check_test_dataset.csv")

connection = sqlite3.connect("database/realitycheck.db")

# Store original dataset
raw_df.to_sql(
    "raw_contestants",
    connection,
    if_exists="replace",
    index=False
)

# Store actual test dataset
test_df.to_sql(
    "test_contestants",
    connection,
    if_exists="replace",
    index=False
)

connection.close()