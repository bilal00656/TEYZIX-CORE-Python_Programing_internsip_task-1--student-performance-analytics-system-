"""
Streamlit dashboard for the Student Performance Analytics System.
Run with:
    streamlit run dashboard.py
"""
import io
import os
import pandas as pd
import streamlit as st

from modules.data_manager import DataManager
from modules.student_manager import StudentManager
from modules.analytics import Analytics
from modules.reporting import Reporter
from modules.visualization import Visualizer
from modules.utils import CHARTS_DIR, REPORTS_DIR

st.set_page_config(page_title="Student Performance Analytics", layout="wide")
st.title("🎓 Student Performance Analytics Dashboard")

# ---- Data source: upload OR default CSV
with st.sidebar:
    st.header("Data Source")
    uploaded = st.file_uploader("Upload students.csv", type=["csv"])

if uploaded:
    df_raw = pd.read_csv(uploaded)
    df = DataManager.validate(df_raw)
else:
    dm = DataManager()
    df = dm.load()

st.sidebar.success(f"{len(df)} records loaded")

tab_data, tab_search, tab_analytics, tab_charts, tab_reports = st.tabs(
    ["Dataset", "Search", "Analytics", "Charts", "Reports"]
)

with tab_data:
    st.subheader("Full Dataset")
    st.dataframe(df, use_container_width=True)

with tab_search:
    q = st.text_input("Search by name, ID, or class")
    if q:
        mask = (
            df["Name"].str.contains(q, case=False, na=False)
            | df["StudentID"].astype(str).str.contains(q)
            | df["Class"].str.contains(q, case=False, na=False)
        )
        st.dataframe(df[mask], use_container_width=True)

with tab_analytics:
    a = Analytics(df)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Top 10 Students**")
        st.dataframe(a.top_students(10), use_container_width=True)
        st.markdown("**Subject Analysis**")
        st.dataframe(a.subject_analysis(), use_container_width=True)
    with col2:
        st.markdown("**Weak Students**")
        st.dataframe(a.weak_students(), use_container_width=True)
        st.markdown("**Class Analysis**")
        st.dataframe(a.class_analysis(), use_container_width=True)

    st.markdown("**Overall Statistics**")
    st.json(a.overall_stats())

with tab_charts:
    if st.button("Generate Charts"):
        v = Visualizer(df)
        v.generate_all()
        st.success("Charts generated.")
    if os.path.isdir(CHARTS_DIR):
        for img in sorted(os.listdir(CHARTS_DIR)):
            if img.endswith(".png"):
                st.image(os.path.join(CHARTS_DIR, img), caption=img)

with tab_reports:
    if st.button("Generate Reports"):
        r = Reporter(df)
        summary = r.generate_summary_report()
        classes = r.generate_class_reports()
        st.success(f"Summary report: {summary}")
        for c in classes:
            st.write(c)

    summary_path = os.path.join(REPORTS_DIR, "summary_report.txt")
    if os.path.exists(summary_path):
        with open(summary_path, "r", encoding="utf-8") as f:
            content = f.read()
        st.download_button("Download summary_report.txt", content,
                           file_name="summary_report.txt")
