import sqlite3
import pandas as pd

connection = sqlite3.connect("database/realitycheck.db")
cursor = connection.cursor()

# Clear previous validation results
cursor.execute("DELETE FROM issue_log;")


# ISSUE 1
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
    CASE
        WHEN first IS NULL THEN 'first'
        WHEN last IS NULL THEN 'last'
        WHEN season_code IS NULL THEN 'season_code'
    END,
    'Missing Value',
    'High',
    'Required contestant information is missing.'
FROM test_contestants
WHERE first IS NULL
   OR last IS NULL
   OR season_code IS NULL;
""")

# ISSUE 2: DUPLICATE RECORDS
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
    'Duplicate contestant record detected.'
FROM test_contestants
GROUP BY first, last, season_code
HAVING COUNT(*) > 1;
""")

# ISSUE 3: INVALID PLACEMENTS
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
    'Final placement is outside the valid range.'
FROM test_contestants
WHERE final_placement < 1
   OR final_placement > total_houseguests;
""")

# ISSUE 4: NEGATIVE WIN COUNTS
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
    'Total wins cannot be negative.'
FROM test_contestants
WHERE total_wins < 0;
""")

connection.commit()


# ISSUE LOG
print("\nISSUE LOG")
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

# ISSUE SUMMARY
print("\nISSUE SUMMARY")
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
