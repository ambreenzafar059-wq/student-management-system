import streamlit as st

def show_sidebar():
    st.sidebar.title("Student Portal")
    st.sidebar.write("Student Management System")
    return st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Students", "Reports"]
    )