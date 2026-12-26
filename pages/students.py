import streamlit as st
import pandas as pd
from components.header import show_header
from utils.helpers import load_students, save_students, SUBJECTS, add_percentage

CLASSES = ["8", "9", "10", "11", "12"]

def add_student():
    st.subheader("Add Student")
    df = load_students()
    with st.form("add_student"):
        name = st.text_input("Student name")
        roll = st.text_input("Roll number")
        class_name = st.selectbox("Class", CLASSES)
        marks = {}
        for subject in SUBJECTS:
            marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=0)
        submitted = st.form_submit_button("Save student")
    if submitted:
        if not name.strip() or not roll.strip():
            st.error("Name and roll number are required.")
        elif roll.strip() in df["roll_number"].astype(str).values:
            st.error("This roll number already exists.")
        else:
            new_id = int(df["student_id"].max()) + 1 if not df.empty else 1
            new_row = {"student_id": new_id, "name": name.strip(),
                       "roll_number": roll.strip(), "class": class_name, **marks}
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            save_students(df)
            st.success("Student added successfully.")
            st.rerun()

def view_students():
    st.subheader("View Students")
    df = load_students()
    if df.empty:
        st.info("No students found. Add students first.")
        return
    search = st.text_input("Search by name")
    classes = ["All"] + sorted(df["class"].astype(str).unique())
    selected = st.selectbox("Filter by class", classes)
    view = df.copy()
    if search:
        view = view[view["name"].str.contains(search, case=False, na=False)]
    if selected != "All":
        view = view[view["class"].astype(str) == selected]
    st.dataframe(add_percentage(view), use_container_width=True)

def edit_student():
    st.subheader("Edit Student")
    df = load_students()
    if df.empty:
        st.info("No students found.")
        return
    roll = st.selectbox("Select roll number", df["roll_number"].astype(str))
    index = df[df["roll_number"].astype(str) == roll].index[0]
    row = df.loc[index]
    with st.form("edit_student"):
        name = st.text_input("Student name", value=str(row["name"]))
        class_name = st.selectbox("Class", CLASSES, index=CLASSES.index(str(row["class"])))
        marks = {}
        for subject in SUBJECTS:
            marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=int(row[subject]))
        submitted = st.form_submit_button("Update student")
    if submitted:
        if not name.strip():
            st.error("Name is required.")
        else:
            df.loc[index, "name"] = name.strip()
            df.loc[index, "class"] = class_name
            for subject in SUBJECTS:
                df.loc[index, subject] = marks[subject]
            save_students(df)
            st.success("Student updated successfully.")
            st.rerun()

def delete_student():
    st.subheader("Delete Student")
    df = load_students()
    if df.empty:
        st.info("No students found.")
        return
    roll = st.selectbox("Select roll number to delete", df["roll_number"].astype(str))
    confirm = st.checkbox("I confirm I want to delete this student")
    if st.button("Delete student"):
        if not confirm:
            st.warning("Please tick the confirmation box first.")
        else:
            df = df[df["roll_number"].astype(str) != roll]
            save_students(df)
            st.success("Student deleted successfully.")
            st.rerun()

def show_students():
    show_header("Students", "Add, view, edit and delete student records")
    tab1, tab2, tab3, tab4 = st.tabs(["Add", "View", "Edit", "Delete"])
    with tab1:
        add_student()
    with tab2:
        view_students()
    with tab3:
        edit_student()
    with tab4:
        delete_student()