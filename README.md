
# RealityCheck — Data Quality Monitoring System

## Project Overview

RealityCheck is a Python and SQL-based data quality monitoring system designed to identify, validate, and track inconsistencies within structured datasets.

Using a dataset of 370 Big Brother contestant records across 26 seasons, the project demonstrates how SQL validation rules and issue tracking can be used to improve data integrity.

## Objectives

- Assess the completeness and consistency of structured data.
- Identify missing values and duplicate records.
- Detect invalid or inconsistent records using SQL.
- Automatically document identified issues in a centralized issue log.

## Technologies

| Python | Data processing and validation |
| Pandas | Data ingestion and profiling |
| SQL | Data querying and validation |

## Dataset

The project uses a dataset containing:

- 370 contestant records
- 49 attributes

A separate testing table is used to introduce simulated errors without modifying the original records.

## Project Structure

```text
RealityCheck/
│
├── data/
│   └── raw/
│       └── big_brother_data.csv
│
├── database/
│   └── realitycheck.db
│
├── main.py
├── create_tables.py
├── inspect_data.py
├── validation.py
├── simulate_errors.py
├── issue_tracking.py
└── README.md
```

## Data Quality Rules

The system implements four validation checks:

| Missing Required Fields | Identifies records missing essential contestant information. |
| Duplicate Detection | Identifies duplicate contestant records within the same season. |
| Placement Validation | Flags placements outside the valid range for a season. |
| Win Count Validation | Identifies negative competition win counts. |

## Issue Tracking

Detected issues are automatically recorded in an SQLite `issue_log` table.

## Testing Approach

To evaluate the validation system, a separate testing table is created from the original dataset.

Controlled errors are introduced to simulate:

1. Missing contestant information.
2. Duplicate contestant records.
3. Invalid final placements.
4. Negative win counts.

The validation rules are then executed against the testing table to verify that these inconsistencies are detected and documented.

The original dataset remains unchanged throughout testing.

## Business Applications

=======
# Reality-TV-Check
A Python and SQL data quality monitoring system

