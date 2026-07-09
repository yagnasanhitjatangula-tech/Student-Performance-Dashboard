import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_data,
    sidebar_filters,
    calculate_average,
    top_student,
)

data = load_data()
data = sidebar_filters(data)

data["Average"] = calculate_average(data)

st.title("Dashboard")
st.caption("Overview of student performance")

st.divider()

avg_score = data["Average"].mean()
highest = data["Average"].max()
attendance = data["Attendance"].mean()
students = len(data)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Students", students)
c2.metric("Average Score", f"{avg_score:.2f}")
c3.metric("Highest Score", f"{highest:.2f}")
c4.metric("Attendance", f"{attendance:.1f}%")

st.divider()

top = top_student(data)

left, right = st.columns([2, 1])

with left:

    st.subheader("Department-wise Average")

    dept_avg = (
        data.groupby("Department")[["Math", "Science", "English"]]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        dept_avg,
        x="Department",
        y=["Math", "Science", "English"],
        barmode="group",
        title="Average Marks by Department",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    st.subheader("Top Performer")

    st.metric("Name", top["Name"])
    st.metric("Department", top["Department"])
    st.metric("Average", f"{top['Average']:.2f}")
    st.metric("Attendance", f"{top['Attendance']}%")

st.divider()


st.subheader("Attendance Progress")

for _, row in data.iterrows():

    st.write(f"**{row['Name']}**")

    st.progress(int(row["Attendance"]))

st.divider()



st.subheader("Top 5 Students")

top5 = (
    data.sort_values("Average", ascending=False)
    [["Name", "Department", "Average"]]
    .head(5)
)

st.dataframe(
    top5,
    use_container_width=True,
    hide_index=True,
)

st.divider()


left, right = st.columns(2)

with left:

    fig = px.pie(
        data,
        names="Department",
        title="Department Distribution",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    subject_avg = pd.DataFrame({
        "Subject": ["Math", "Science", "English"],
        "Average": [
            data["Math"].mean(),
            data["Science"].mean(),
            data["English"].mean(),
        ],
    })

    fig = px.bar(
        subject_avg,
        x="Subject",
        y="Average",
        title="Average Marks by Subject",
        template="plotly_white",
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Student Records")

st.dataframe(
    data,
    use_container_width=True,
    hide_index=True,
)