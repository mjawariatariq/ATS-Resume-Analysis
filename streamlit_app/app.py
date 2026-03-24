import sys
import os
import streamlit as st
import pandas as pd
import requests
from datetime import datetime

# Add backend path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import run_full_analysis

st.set_page_config(page_title="Resume Analysis Admin", layout="wide")

# --- Tabs ---
tab1, tab2, tab3 = st.tabs([
    "📤 Upload & Analyze",
    "📊 Admin Dashboard",
    "📅 Schedule Interview"
])

# === Tab 1: Upload & Analyze ===
with tab1:
    st.title("📤 Upload Multiple Resumes")
    uploaded_files = st.file_uploader("Upload Resumes (PDF)", type=["pdf"], accept_multiple_files=True)

    if uploaded_files:
        for i, uploaded_file in enumerate(uploaded_files):
            file_path = f"temp_upload_{i}_{uploaded_file.name}"
            with open(file_path, "wb") as f:
                f.write(uploaded_file.read())

            st.info(f"Analyzing {uploaded_file.name}...")
            try:
                report_path, summary = run_full_analysis(file_path)
                st.success(f"✅ Done: {uploaded_file.name}")
                with open(report_path, "rb") as f:
                    st.download_button(
                        label="📥 Download Report",
                        data=f,
                        file_name=os.path.basename(report_path),
                        key=f"download_{i}_{uploaded_file.name}"  # Unique key
                    )
            except Exception as e:
                st.error(f"❌ Error analyzing {uploaded_file.name}: {e}")

# === Tab 2: Admin Dashboard ===
with tab2:
    st.title("📊 Admin Dashboard")
    log_path = "reports/report_log.csv"

    if not os.path.exists(log_path):
        st.warning("No reports logged yet. Upload resumes first.")
    else:
        df = pd.read_csv(log_path)

        st.subheader("📈 Filter Candidates")
        match_filter = st.slider("Match Score", 0, 100, (0, 100))
        fraud_filter = st.slider("Fraud Flags", 0, 10, (0, 10))

        filtered_df = df[
            (df["Match Score"].between(*match_filter)) &
            (df["Fraud Flags"].between(*fraud_filter))
        ]

        st.dataframe(filtered_df, use_container_width=True)

        st.subheader("📥 Download Previous Reports")
        for i, name in enumerate(filtered_df["Name"]):
            path = f"reports/{name}_report.pdf"
            if os.path.exists(path):
                with open(path, "rb") as f:
                    st.download_button(
                        label=f"📄 Download {name}'s Report",
                        data=f,
                        file_name=os.path.basename(path),
                        key=f"past_report_{i}_{name}"  # Unique key
                    )

# === Tab 3: Schedule Interview ===
with tab3:
    st.title("📅 Schedule an Interview")
    st.markdown("Use this form to schedule interviews with shortlisted candidates.")

    candidate_email = st.text_input("Candidate Email")
    interviewer_email = st.text_input("Interviewer Email")

    date = st.date_input("Pick a Date")
    time = st.time_input("Pick a Time")

    if st.button("Schedule Interview"):
        if not (candidate_email and interviewer_email):
            st.warning("Please fill in all fields.")
        else:
            iso_datetime = datetime.combine(date, time).isoformat()
            try:
                res = requests.post("http://127.0.0.1:8000/api/schedule-interview", json={
                    "candidate_email": candidate_email,
                    "interviewer_email": interviewer_email,
                    "date_time": iso_datetime
                })
                if res.status_code == 200:
                    st.success("✅ Interview Scheduled!")
                    st.markdown(f"[🟢 Join Interview Link]({res.json()['event_link']})")
                else:
                    st.error("Failed to schedule interview.")
            except Exception as e:
                st.error(f"Error: {e}")