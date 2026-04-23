import streamlit as st

st.title("📁My Projects & Achievements")

projects = {
    "MIS Database System ": "A system designed to manage and organize information efficiently.",
    "Environmental Puzzle Games": "An interactive game promoting environmental awareness.",
    "Student Grade Databse System (SPNHS)": "A system for managing student grades and records.",
    "OS File System" : "A project focused on file organization an management in operating system.",
    "My Barista Portfolio (Personal Site)" : "A personal website showcasing barista skills and experience.",
}
certifications = {
    "Cisco CSS Essentials Certificate" : "Certification in CSS Fundamentals.",
    "Cisco HTML Essentials Certificate" : "Certification in HTML basics.",
    "CSE (SimpliLearn) Certification" : "Course Certification in Computer Science Engineering basics.",
}


for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)