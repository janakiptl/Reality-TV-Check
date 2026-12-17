# RealityCheck – Data Quality Monitoring

## Project Overview

RealityCheck is a project  of a data quality monitoring system built to apply and strengthen my Python and SQL skills in a manner that combines my interest in Reality TV competition shows.

Using a Big Brother contestant dataset, RealityCheck currently focuses on detecting four common types of data errors found in reaility tv data sets and displaying the results through an interactive dashboard While this project is ongoing the current version establishes the foundational structure and functionality.

## Current Features

**1. Data Management**
- Load and store datasets using Python and SQLite.
- Organize data into a structured database environment.

**2. Data Validation**

Currently implements four SQL-based validation checks:

- Missing required fields
- Duplicate contestant records
- Invalid final placements
- Negative win counts

**3. Issue Tracking**
- Record detected errors in a dedicated SQLite issue log.
- Categorize issues by type and severity.

**4. Dashboard**

Built with Streamlit and Plotly to display:

- Total records checked
- Total issues detected
- High and medium severity issue counts
- Issues by category
- Issues by severity
- Recent detected issues

## Project Structure

```text
RealityCheck/
│
├── data/
│   ├── raw/
│   └── Testing/
│
├── database/
│   └── realitycheck.db
│
├── dashboard/
│   └── app.py
│
├── main.py
├── create_tables.py
├── validation.py
├── issue_tracking.py
├── run.py
├── requirements.txt
└── README.md
```
## How to Run RealityCheck

Follow these steps to run RealityCheck locally.

**1. Clone the repository**

```bash
git clone https://github.com/janakiptl/Reality-TV-Check.git
cd Reality-TV-Check
```

**2. Create and activate a virtual environment (recommended)**

On macOS/Linux:

```bash
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run RealityCheck**

```bash
python run.py
```
Once launched, Streamlit will provide a local URL (typically `http://localhost:8501`) where the RealityCheck dashboard can be viewed in your browser.

## What's Next?

RealityCheck is currently still a work in progress. Moving forward I am working to:

- Expand validation rules to detect additional types of data quality issues.
- Introduce more flexible data exploration and validation capabilities.
- Enhance dashboard functionality and analytical reporting.

Note: AI tools (ChatGPT) were used as a supplementary resource for troubleshooting, debugging, and guidance throughout development.
