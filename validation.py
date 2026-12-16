import sqlite3
import pandas as pd


connection = sqlite3.connect("database/realitycheck.db")

print("DATA QUALITY VALIDATION")

# CHECK 1
query_missing = """
SELECT *
FROM test_contestants
WHERE first IS NULL
   OR last IS NULL
   OR season_code IS NULL;
"""
missing = pd.read_sql_query(query_missing, connection)
print("\n1. MISSING REQUIRED FIELDS")
print("Issues found:", len(missing))


# CHECK 2
query_duplicates = """
SELECT
    first,
    last,
    season_code,
    COUNT(*) AS duplicate_count
FROM test_contestants
GROUP BY first, last, season_code
HAVING COUNT(*) > 1;
"""
duplicates = pd.read_sql_query(query_duplicates, connection)
print("\n2. DUPLICATE CONTESTANT RECORDS")
print("Issues found:", len(duplicates))


# CHECK 3
query_placements = """
SELECT *
FROM test_contestants
WHERE final_placement < 1
   OR final_placement > total_houseguests;
"""
placements = pd.read_sql_query(query_placements, connection)
print("\n3. INVALID FINAL PLACEMENTS")
print("Issues found:", len(placements))


# CHECK 4
query_wins = """
SELECT *
FROM test_contestants
WHERE total_wins < 0;
"""
wins = pd.read_sql_query(query_wins, connection)
print("\n4. NEGATIVE WIN COUNTS")
print("Issues found:", len(wins))


connection.close()
