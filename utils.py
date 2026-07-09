import streamlit as st
import pandas as pd


@st.cache_data
def load_data():
    data = pd.read_csv("file.csv")
    return data


def sidebar_filters(data):

    st.sidebar.title("Filters")

    department = st.sidebar.selectbox(
        "Department",
        ["All"] + sorted(data["Department"].unique().tolist())
    )


    year = st.sidebar.selectbox(
        "Year",
        ["All"] + sorted(data["Year"].unique().tolist())
    )


    search = st.sidebar.text_input(
        "Search Student"
    )


    filtered = data.copy()

    if department != "All":
        filtered = filtered[
            filtered["Department"] == department
        ]

    if year != "All":
        filtered = filtered[
            filtered["Year"] == year
        ]

    if search:

        filtered = filtered[
            filtered["Name"]
            .str.contains(search, case=False)
        ]

    return filtered


def calculate_average(data):

    return data[
        ["Math", "Science", "English"]
    ].mean(axis=1)


def top_student(data):

    temp = data.copy()

    temp["Average"] = calculate_average(temp)

    return temp.sort_values(
        "Average",
        ascending=False
    ).iloc[0]


def download_button(data):

    csv = data.to_csv(index=False)

    st.download_button(
        label="Download Filtered Dataset",
        data=csv,
        file_name="filtered_students.csv",
        mime="text/csv"
    )