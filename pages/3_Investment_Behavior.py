import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Investment Behavior",
    page_icon="💰",
    layout="wide"
)

# ==========================================
# Load Dataset
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("data/processed/clustered_dataset.csv")

df = load_data()

# ==========================================
# Title
# ==========================================

st.title("💰 Investment Behavior Dashboard")

st.markdown(
    "Analyze customer investment behavior using machine learning features."
)

st.divider()

# ==========================================
# Sidebar
# ==========================================

st.sidebar.header("Filters")

cluster = st.sidebar.multiselect(
    "Select Cluster",
    sorted(df["Cluster"].unique()),
    default=sorted(df["Cluster"].unique())
)

filtered = df[df["Cluster"].isin(cluster)]

# ==========================================
# KPI Cards
# ==========================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Buyers", len(filtered))

c2.metric(
    "Average Age",
    round(filtered["age"].mean(),2)
)

c3.metric(
    "Average Satisfaction",
    round(filtered["satisfaction_score"].mean(),2)
)

c4.metric(
    "Clusters",
    filtered["Cluster"].nunique()
)

st.divider()

# ==========================================
# Loan Applied
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="loan_applied",
        color="Cluster",
        barmode="group",
        title="Loan Applied Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="loan_applied",
        color="Cluster",
        title="Loan Applied by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Acquisition Purpose
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="acquisition_purpose",
        color="Cluster",
        title="Acquisition Purpose"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="acquisition_purpose",
        color="Cluster",
        title="Purpose by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Client Type
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="client_type",
        color="Cluster",
        title="Client Type Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="client_type",
        color="Cluster",
        title="Client Type by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Referral Channel
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="referral_channel",
        color="Cluster",
        title="Referral Channel"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="referral_channel",
        color="Cluster",
        title="Referral Channel by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Scatter Plot
# ==========================================

fig = px.scatter(
    filtered,
    x="age",
    y="satisfaction_score",
    color="Cluster",
    hover_data=["loan_applied", "acquisition_purpose"],
    title="Age vs Satisfaction"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Cluster Summary
# ==========================================

st.subheader("Cluster Wise Summary")

summary = filtered.groupby("Cluster").agg({
    "age":"mean",
    "loan_applied":"mean",
    "acquisition_purpose":"mean",
    "client_type":"mean",
    "satisfaction_score":"mean"
}).round(2)

st.dataframe(summary, use_container_width=True)

# ==========================================
# Download
# ==========================================

csv = filtered.to_csv(index=False)

st.download_button(
    "⬇ Download Investment Report",
    csv,
    "investment_behavior.csv",
    "text/csv"
)

st.success("Investment Behavior Dashboard Loaded Successfully ✅")