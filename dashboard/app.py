
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px


# PAGE CONFIGURATION
st.set_page_config(
    page_title="RealityCheck | Data Quality",
    page_icon="📊",
    layout="wide"
)

DB_PATH = "database/realitycheck.db"

# DATABASE CONNECTION
@st.cache_data(ttl=10)
def load_data():
    conn = sqlite3.connect(DB_PATH)

    contestants = pd.read_sql(
        "SELECT * FROM test_contestants", conn
    )

    issues = pd.read_sql(
        "SELECT * FROM issue_log", conn
    )

    conn.close()

    return contestants, issues


contestants, issues = load_data()

# CUSTOM STYLING
st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}
[data-testid="stMetric"] {
    background-color: #151F32;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #26364D;
}
[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
}
[data-testid="stMetricLabel"] p {
    color: #FFFFFF !important;
}
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}
h1, h2, h3 {
    color: #F1F5F9;
}
</style>
""", unsafe_allow_html=True)


# OVERVIEW
st.title("Data Quality Overview")
total_records = len(contestants)
total_issues = len(issues)
high_issues = len( issues[issues["severity"] == "High"])
medium_issues = len( issues[issues["severity"] == "Medium"])

# KPI CARDS
col1, col2, col3, col4 = st.columns(4)
col1.metric("Records Checked", total_records)
col2.metric("Issues Detected", total_issues)
col3.metric("High Severity", high_issues)
col4.metric("Medium Severity", medium_issues)
st.divider()

# CHARTS
left, right = st.columns(2)

with left:
    st.subheader("Issues by Category")

    issue_counts = (
        issues["issue_type"]
        .value_counts()
        .reset_index()
    )

    issue_counts.columns = ["Issue Type", "Count"]

    fig = px.bar(
        issue_counts,
        x="Issue Type",
        y="Count",
        color="Issue Type",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Issues by Severity")

    severity_counts = (
        issues["severity"]
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = ["Severity", "Count"]

    fig = px.pie(
        severity_counts,
        names="Severity",
        values="Count",
        hole=0.55,
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()


# RECENT ISSUES
st.subheader("Recent Issues")
st.dataframe(
    issues.sort_values("issue_id", ascending=False),
    use_container_width=True,
    hide_index=True
)
