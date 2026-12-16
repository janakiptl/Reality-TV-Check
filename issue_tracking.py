import sqlite3
import pandas as pd

connection = sqlite3.connect("database/realitycheck.db")
cursor = connection.cursor()

# Remove previous simulated issues so rerunning
# this demonstration doesn't create duplicate log entries.
cursor.execute("""
DELETE FROM issue_log
WHERE description LIKE 'Simulated test:%';
""")

# ISSUE 1: Missing required first name
cursor.execute("""
INSERT INTO issue_log (
    contestant_id,
    season_code,
    column_name,
    issue_type,
    severity,
    description
)
SELECT
    CAST("index" AS TEXT),
    season_code,
    'first',
    'Missing Value',
    'High',
    'Simulated test: Contestant first name is missing.'
FROM test_contestants
WHERE first IS NULL;
""")

# ISSUE 2: Duplicate contestant
cursor.execute("""
INSERT INTO issue_log (
    contestant_id,
    season_code,
    column_name,
    issue_type,
    severity,
    description
)
SELECT
    CAST(MIN("index") AS TEXT),
    season_code,
    'first, last, season_code',
    'Duplicate Record',
    'Medium',
    'Simulated test: Duplicate contestant record detected.'
FROM test_contestants
GROUP BY first, last, season_code
HAVING COUNT(*) > 1;
""")

# ISSUE 3: Invalid final placement
cursor.execute("""
INSERT INTO issue_log (
    contestant_id,
    season_code,
    column_name,
    issue_type,
    severity,
    description
)
SELECT
    CAST("index" AS TEXT),
    season_code,
    'final_placement',
    'Invalid Placement',
    'High',
    'Simulated test: Final placement exceeds season contestant count.'
FROM test_contestants
WHERE final_placement < 1
   OR final_placement > total_houseguests;
""")

# ISSUE 4: Negative win count
cursor.execute("""
INSERT INTO issue_log (
    contestant_id,
    season_code,
    column_name,
    issue_type,
    severity,
    description
)
SELECT
    CAST("index" AS TEXT),
    season_code,
    'total_wins',
    'Invalid Value',
    'Medium',
    'Simulated test: Total wins cannot be negative.'
FROM test_contestants
WHERE total_wins < 0;
""")

connection.commit()

# Display issue log
print("\nREALITYCHECK - ISSUE LOG")
print("------------------------")

issues = pd.read_sql_query("""
SELECT
    issue_id,
    contestant_id,
    issue_type,
    severity,
    status
FROM issue_log
ORDER BY issue_id;
""", connection)

print(issues.to_string(index=False))

# Display issue summary
print("\nISSUE SUMMARY")
print("-------------")

summary = pd.read_sql_query("""
SELECT
    severity,
    COUNT(*) AS total_issues
FROM issue_log
GROUP BY severity;
""", connection)

print(summary.to_string(index=False))

print("\nIssue tracking completed.")

connection.close()
