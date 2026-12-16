
import sqlite3

# Connect to existing database
connection = sqlite3.connect("database/realitycheck.db")

cursor = connection.cursor()

# 1. Create clean contestants table
cursor.execute("""
CREATE TABLE IF NOT EXISTS clean_contestants AS
SELECT *
FROM raw_contestants
WHERE 1 = 0;
""")

# 2. Create seasons table
cursor.execute("""
CREATE TABLE IF NOT EXISTS seasons (
    season_code TEXT PRIMARY KEY,
    contestant_count INTEGER
);
""")

# 3. Create issue log table
cursor.execute("""
CREATE TABLE IF NOT EXISTS issue_log (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    contestant_id TEXT,
    season_code TEXT,
    column_name TEXT,
    issue_type TEXT,
    severity TEXT,
    description TEXT,
    status TEXT DEFAULT 'Open',
    date_detected TEXT DEFAULT CURRENT_TIMESTAMP,
    resolution TEXT
);
""")


# 4. Verify tables were created
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table';
""")

tables = cursor.fetchall()

print("\nTables in database:")
for table in tables:
    print(table[0])

connection.close()