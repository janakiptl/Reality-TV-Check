import sqlite3

connection = sqlite3.connect("database/realitycheck.db")
cursor = connection.cursor()

# Create a fresh testing copy of the original data
cursor.execute("DROP TABLE IF EXISTS test_contestants")

cursor.execute("""
CREATE TABLE test_contestants AS
SELECT *
FROM raw_contestants;
""")

# ERROR 1
cursor.execute("""
UPDATE test_contestants
SET first = NULL
WHERE rowid = (
    SELECT rowid
    FROM test_contestants
    ORDER BY rowid
    LIMIT 1 OFFSET 0
);
""")

# ERROR 2
cursor.execute("""
UPDATE test_contestants
SET final_placement = total_houseguests + 5
WHERE rowid = (
    SELECT rowid
    FROM test_contestants
    ORDER BY rowid
    LIMIT 1 OFFSET 1
);
""")

# ERROR 3
cursor.execute("""
UPDATE test_contestants
SET total_wins = -1
WHERE rowid = (
    SELECT rowid
    FROM test_contestants
    ORDER BY rowid
    LIMIT 1 OFFSET 2
);
""")

# ERROR 4
cursor.execute("""
INSERT INTO test_contestants
SELECT *
FROM test_contestants
WHERE rowid = (
    SELECT rowid
    FROM test_contestants
    ORDER BY rowid
    LIMIT 1 OFFSET 3
);
""")

connection.commit()

# Verify testing record count
result = cursor.execute("""
SELECT COUNT(*)
FROM test_contestants;
""").fetchone()

print("SIMULATED ERRORS CREATED")
print("Testing records:", result[0])
print("Four simulated data-quality issues introduced.")

connection.close()
