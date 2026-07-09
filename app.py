import streamlit as st
from utils import (
    load_data,
    sidebar_filters,
    calculate_average,
    top_student,
    download_button,
)

st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)


data = load_data()
filtered = sidebar_filters(data)



st.markdown(
    "<h1 style='text-align:center;'>Student Performance Dashboard</h1>",
    unsafe_allow_html=True,
)

st.markdown(
    "<h4 style='text-align:center;color:gray;'>Academic Analytics and Performance Monitoring</h4>",
    unsafe_allow_html=True,
)

st.divider()


average = calculate_average(filtered).mean()

highest = filtered[["Math", "Science", "English"]].max().max()

attendance = filtered["Attendance"].mean()

students = len(filtered)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", students)

c2.metric("Average Score", f"{average:.2f}")

c3.metric("Highest Score", highest)

c4.metric("Average Attendance", f"{attendance:.1f}%")

st.divider()


top = top_student(filtered)

left, right = st.columns([2, 1])

with left:

    st.subheader("Filtered Student Dataset")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True,
    )

with right:

    st.subheader("Top Performer")

    st.metric("Student", top["Name"])

    st.metric("Department", top["Department"])

    st.metric("Average", f"{top['Average']:.2f}")

    st.metric("Attendance", f"{top['Attendance']}%")

st.divider()

download_button(filtered)

st.divider()

st.info(
    "Use the navigation menu on the left to open the Dashboard, Charts, and Statistics pages."
)