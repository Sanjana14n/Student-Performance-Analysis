import streamlit as st
import pandas as pd
import plotly.express as px

# ---------- PAGE ----------
st.set_page_config(
    page_title="Student Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- LIGHT UI ----------
st.markdown("""
<style>
.stApp {
    background-color: white;
    color: #2c2c2c;
}

section[data-testid="stSidebar"] {
    background-color: #f5f7fb;
}

.stPlotlyChart {
    border-radius: 10px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    border: 1px solid #e0e0e0;
    padding: 10px;
}

.section-title {
    margin-top: 1.5rem;
    margin-bottom: 0.5rem;
    border-bottom: 1px solid #e0e0e0;
    padding-bottom: 0.3rem;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("## 📊 Student Performance Dashboard")
st.caption("Analyze study habits and student performance")

# ---------- LOAD DATA ----------
df = pd.read_csv("data.csv")

# ---------- SIDEBAR FILTER ----------
st.sidebar.title("🔎 Filters")

min_study = st.sidebar.slider("Minimum Study Hours", 1, 8, 1)
max_phone = st.sidebar.slider("Max Phone Hours", 1, 8, 8)

filtered = df[
    (df["study_hours"] >= min_study) &
    (df["phone_hours"] <= max_phone)
]

# ---------- KPI ----------
st.markdown('<div class="section-title">Key Metrics</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

avg_marks = filtered["marks"].mean()
max_marks = filtered["marks"].max()
count = len(filtered)

col1.metric("📊 Average Marks", round(avg_marks, 2))
col2.metric("🏆 Highest Marks", max_marks)
col3.metric("👥 Students", count)

# ---------- CHARTS ----------
st.markdown('<div class="section-title">Visual Analysis</div>', unsafe_allow_html=True)

c1, c2 = st.columns(2)

# Study vs Marks
with c1:
    fig1 = px.scatter(
        filtered,
        x="study_hours",
        y="marks",
        color="marks",
        title="Study Hours vs Marks",
        template="plotly_white"
    )
    st.plotly_chart(fig1, use_container_width=True)

# Phone vs Marks
with c2:
    fig2 = px.scatter(
        filtered,
        x="phone_hours",
        y="marks",
        color="marks",
        title="Phone Usage vs Marks",
        template="plotly_white"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ---------- EXTRA CHARTS ----------
st.markdown('<div class="section-title">More Insights</div>', unsafe_allow_html=True)

# Marks Distribution
fig3 = px.histogram(
    filtered,
    x="marks",
    nbins=10,
    title="Marks Distribution",
    template="plotly_white"
)
st.plotly_chart(fig3, use_container_width=True)

# Study Trend
fig4 = px.line(
    filtered.sort_values("study_hours"),
    x="study_hours",
    y="marks",
    markers=True,
    title="Study vs Marks Trend",
    template="plotly_white"
)
st.plotly_chart(fig4, use_container_width=True)

# ---------- INSIGHTS ----------
st.markdown('<div class="section-title">Insights</div>', unsafe_allow_html=True)

if filtered["study_hours"].corr(filtered["marks"]) > 0:
    st.success("More study hours → higher marks")

if filtered["phone_hours"].corr(filtered["marks"]) < 0:
    st.warning("More phone usage → lower marks")

# ---------- DATA ----------
st.markdown('<div class="section-title">Dataset</div>', unsafe_allow_html=True)
st.dataframe(filtered)

# ---------- FOOTER ----------
st.markdown("---")
st.caption("Created by You 🚀 | Data Analytics Project")