import streamlit as st
import plotly.express as px
from components.header import show_header
from utils.helpers import load_students, SUBJECTS, add_percentage

def show_dashboard():
    show_header("Dashboard", "Class and performance statistics")
    df = load_students()
    if df.empty:
        st.info("No students found. Add students first.")
        return

    classes = ["All"] + sorted(df["class"].astype(str).unique())
    selected = st.selectbox("Class", classes)
    view = df if selected == "All" else df[df["class"].astype(str) == selected]
    view = add_percentage(view)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Students", len(view))
    c2.metric("Classes", view["class"].nunique())
    c3.metric("Average %", f"{view['percentage'].mean():.1f}%")
    c4.metric("Passing", int((view["percentage"] >= 50).sum()))

    enrollment = view.groupby("class").size().reset_index(name="students")
    enrollment["class"] = "Class " + enrollment["class"].astype(str)    
    st.plotly_chart(
        px.bar(enrollment, x="class", y="students", title="Students by Class"),
        use_container_width=True
    )

    subject_avg = view[SUBJECTS].mean().rename_axis("subject").reset_index(name="average_marks")
    st.plotly_chart(
        px.bar(subject_avg, x="subject", y="average_marks", title="Average Marks by Subject"),
        use_container_width=True
    )