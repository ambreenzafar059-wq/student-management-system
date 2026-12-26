import streamlit as st
import pandas as pd
from io import BytesIO
from components.header import show_header
from utils.helpers import load_students, SUBJECTS, add_percentage

def show_reports():
    show_header("Reports", "Filter and download student reports")
    df = load_students()
    if df.empty:
        st.info("No student records available.")
        return

    classes = ["All"] + sorted(df["class"].astype(str).unique())
    selected_class = st.selectbox("Class", classes)
    subject = st.selectbox("Subject", ["All"] + SUBJECTS)

    filtered = df.copy()
    if selected_class != "All":
        filtered = filtered[filtered["class"].astype(str) == selected_class]

    if subject == "All":
        filtered = add_percentage(filtered)
    else:
        filtered = filtered[["student_id", "name", "roll_number", "class", subject]]

    st.dataframe(filtered, use_container_width=True)

    st.download_button(
        "Download CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="student_report.csv",
        mime="text/csv"
    )

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        filtered.to_excel(writer, index=False, sheet_name="Student Report")
    st.download_button(
        "Download Excel",
        data=buffer.getvalue(),
        file_name="student_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )