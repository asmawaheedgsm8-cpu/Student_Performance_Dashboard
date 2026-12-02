
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Dashboard", layout="wide")


st.markdown("""
<style>
.stApp {
    background: #EAF2FF;
}

.block-container {
    padding-top: 2rem;
}

h1 {
    color: #123B68 !important;
    font-size: 38px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #24527A !important;
}

div[data-testid="stMetric"] {
    background: white;
    border: 2px solid #B8D4F5;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(30,80,140,0.12);
}

div[data-testid="stMetricLabel"] {
    color: #24527A !important;
    font-weight: bold;
}

div[data-testid="stMetricValue"] {
    color: #1261B0 !important;
    font-weight: bold;
}

section[data-testid="stSidebar"] {
    background-color: #D8E8FC;
}
</style>
""", unsafe_allow_html=True)


st.title("Student Performance Dashboard")

df = pd.read_csv("StudentsPerformance.csv")

# Filters
st.sidebar.header("Student Filters")

gender = st.sidebar.multiselect(
    "Select Gender",
    df["gender"].unique(),
    default=df["gender"].unique()
)

race = st.sidebar.multiselect(
    "Select Race/Ethnicity",
    df["race/ethnicity"].unique(),
    default=df["race/ethnicity"].unique()
)

education = st.sidebar.multiselect(
    "Parental Education",
    df["parental level of education"].unique(),
    default=df["parental level of education"].unique()
)

# Filtered Data
filtered_df = df[
    (df["gender"].isin(gender)) &
    (df["race/ethnicity"].isin(race)) &
    (df["parental level of education"].isin(education))
]


st.subheader("Student Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_df))

col2.metric(
    "Average Math",
    round(filtered_df["math score"].mean(), 2) if len(filtered_df) else 0
)

col3.metric(
    "Average Reading",
    round(filtered_df["reading score"].mean(), 2) if len(filtered_df) else 0
)

col4.metric(
    "Average Writing",
    round(filtered_df["writing score"].mean(), 2) if len(filtered_df) else 0
)

st.subheader("Student Data")
st.dataframe(filtered_df, use_container_width=True)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered CSV",
    data=csv,
    file_name="student_performance.csv",
    mime="text/csv"
)


# Chart
st.subheader("Math Score Distribution")

fig = px.histogram(
    filtered_df,
    x="math score",
    color="gender",
    title="Math Score Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# Reading vs Writing Chart

st.subheader("Reading vs Writing Scores")

fig2 = px.scatter(
    filtered_df,
    x="reading score",
    y="writing score",
    color="gender",
    title="Reading vs Writing Performance"
)

st.plotly_chart(fig2, use_container_width=True)


# Average Scores by Gender

st.subheader("Average Scores by Gender")

gender_avg = filtered_df.groupby("gender")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

fig3 = px.bar(
    gender_avg,
    x="gender",
    y=["math score", "reading score", "writing score"],
    barmode="group",
    title="Subject-wise Average Performance"
)

st.plotly_chart(fig3, use_container_width=True)
