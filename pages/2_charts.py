import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from utils import load_data, sidebar_filters, download_button

# ---------------- Load Data ---------------- #

data = load_data()
data = sidebar_filters(data)

st.title("Charts")
st.caption("Interactive Data Visualization")

st.divider()

# ---------------- Chart Settings ---------------- #

st.subheader("Chart Builder")

numeric_columns = ["Math", "Science", "English", "Attendance"]
all_columns = list(data.columns)

col1, col2, col3 = st.columns(3)

with col1:
    chart_type = st.selectbox(
        "Chart Type",
        ["Line", "Bar", "Scatter"]
    )

with col2:
    x_axis = st.selectbox(
        "X Axis",
        all_columns,
        index=1
    )

with col3:
    y_axis = st.selectbox(
        "Y Axis",
        numeric_columns
    )

st.divider()

# ---------------- Main Chart ---------------- #

if chart_type == "Line":

    fig = px.line(
        data,
        x=x_axis,
        y=y_axis,
        color="Department",
        template="plotly_white",
        markers=True,
        title=f"{y_axis} vs {x_axis}"
    )

elif chart_type == "Bar":

    fig = px.bar(
        data,
        x=x_axis,
        y=y_axis,
        color="Department",
        template="plotly_white",
        title=f"{y_axis} vs {x_axis}"
    )

else:

    fig = px.scatter(
        data,
        x=x_axis,
        y=y_axis,
        color="Department",
        size="Attendance",
        hover_name="Name",
        template="plotly_white",
        title=f"{y_axis} vs {x_axis}"
    )

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Two Charts ---------------- #

left, right = st.columns(2)

with left:

    fig = px.bar(
        data,
        x="Name",
        y="Attendance",
        color="Department",
        template="plotly_white",
        title="Attendance"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.pie(
        data,
        names="Department",
        template="plotly_white",
        title="Department Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Subject Comparison ---------------- #

st.subheader("Subject Comparison")

subjects = ["Math", "Science", "English"]

fig = px.box(
    data,
    y=subjects,
    template="plotly_white",
    title="Marks Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- Correlation Heatmap ---------------- #

st.subheader("Correlation Heatmap")

corr = data[
    ["Math", "Science", "English", "Attendance"]
].corr()

heatmap = go.Figure(
    data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        text=corr.round(2).values,
        texttemplate="%{text}",
        colorscale="Blues"
    )
)

heatmap.update_layout(
    template="plotly_white",
    height=500
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

st.divider()

# ---------------- Dataset ---------------- #

st.subheader("Filtered Dataset")

st.dataframe(
    data,
    use_container_width=True,
    hide_index=True
)

st.divider()

download_button(data)