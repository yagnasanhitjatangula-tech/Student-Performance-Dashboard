import streamlit as st
import pandas as pd

from utils import (
    load_data,
    sidebar_filters,
    calculate_average,
    download_button
)

# ---------------- Load Data ---------------- #

data = load_data()
data = sidebar_filters(data)

data["Average"] = calculate_average(data)

# ---------------- Title ---------------- #

st.title("Statistics")
st.caption("Detailed Statistical Analysis")

st.divider()

# ---------------- Summary Metrics ---------------- #

c1, c2, c3, c4 = st.columns(4)

c1.metric("Students", len(data))
c2.metric("Average Score", f"{data['Average'].mean():.2f}")
c3.metric("Highest Score", f"{data['Average'].max():.2f}")
c4.metric("Average Attendance", f"{data['Attendance'].mean():.1f}%")

st.divider()

# ---------------- Subject Statistics ---------------- #

st.subheader("Subject Statistics")

subject_stats = pd.DataFrame({
    "Average": [
        data["Math"].mean(),
        data["Science"].mean(),
        data["English"].mean()
    ],
    "Highest": [
        data["Math"].max(),
        data["Science"].max(),
        data["English"].max()
    ],
    "Lowest": [
        data["Math"].min(),
        data["Science"].min(),
        data["English"].min()
    ],
    "Standard Deviation": [
        data["Math"].std(),
        data["Science"].std(),
        data["English"].std()
    ]
},
index=["Math","Science","English"])

st.dataframe(
    subject_stats,
    use_container_width=True
)

st.divider()

# ---------------- Department Statistics ---------------- #

st.subheader("Department Statistics")

dept_stats = (
    data.groupby("Department")
    [["Math","Science","English","Attendance"]]
    .mean()
)

st.dataframe(
    dept_stats,
    use_container_width=True
)

st.divider()

# ---------------- Overall Statistical Summary ---------------- #

st.subheader("Overall Statistical Summary")

st.dataframe(
    data.describe(),
    use_container_width=True
)

st.divider()

# ---------------- Top & Bottom Students ---------------- #

left, right = st.columns(2)

with left:

    st.subheader("Top 5 Students")

    top = (
        data.sort_values(
            "Average",
            ascending=False
        )
        [["Name","Department","Average"]]
        .head(5)
    )

    st.dataframe(
        top,
        hide_index=True,
        use_container_width=True
    )

with right:

    st.subheader("Bottom 5 Students")

    bottom = (
        data.sort_values(
            "Average"
        )
        [["Name","Department","Average"]]
        .head(5)
    )

    st.dataframe(
        bottom,
        hide_index=True,
        use_container_width=True
    )

st.divider()

# ---------------- Attendance Leaderboard ---------------- #

st.subheader("Attendance Leaderboard")

attendance = data.sort_values(
    "Attendance",
    ascending=False
)

for _, row in attendance.iterrows():

    st.write(
        f"**{row['Name']}** ({row['Attendance']}%)"
    )

    st.progress(int(row["Attendance"]))

st.divider()

# ---------------- Department Distribution ---------------- #

st.subheader("Department Distribution")

dept = (
    data["Department"]
    .value_counts()
    .rename_axis("Department")
    .reset_index(name="Students")
)

st.dataframe(
    dept,
    hide_index=True,
    use_container_width=True
)

st.divider()

# ---------------- Missing Values ---------------- #

st.subheader("Missing Values")

missing = pd.DataFrame({
    "Column": data.columns,
    "Missing Values": data.isnull().sum().values
})

st.dataframe(
    missing,
    hide_index=True,
    use_container_width=True
)

st.divider()

# ---------------- Download ---------------- #

download_button(data)