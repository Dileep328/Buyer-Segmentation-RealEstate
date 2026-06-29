import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Buyer Segmentation",
    page_icon="👥",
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

st.title("👥 Buyer Segmentation Dashboard")
st.markdown("Machine Learning based Buyer Segmentation Analysis")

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
c2.metric("Clusters", filtered["Cluster"].nunique())
c3.metric("Average Age", round(filtered["age"].mean(), 2))
c4.metric("Average Satisfaction", round(filtered["satisfaction_score"].mean(), 2))

st.divider()

# ==========================================
# Cluster Distribution
# ==========================================

col1, col2 = st.columns(2)

with col1:

    cluster_df = (
        filtered["Cluster"]
        .value_counts()
        .reset_index()
    )

    cluster_df.columns = ["Cluster", "Count"]

    fig = px.pie(
        cluster_df,
        names="Cluster",
        values="Count",
        hole=0.45,
        title="Buyer Cluster Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.bar(
        cluster_df,
        x="Cluster",
        y="Count",
        color="Cluster",
        text="Count",
        title="Cluster Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Age Analysis
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="age",
        color="Cluster",
        nbins=25,
        title="Age Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="age",
        color="Cluster",
        title="Age by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Satisfaction Analysis
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="satisfaction_score",
        color="Cluster",
        title="Customer Satisfaction"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="satisfaction_score",
        color="Cluster",
        title="Satisfaction by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Correlation Matrix
# ==========================================

st.subheader("Feature Correlation")

corr = filtered.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Scatter Plot
# ==========================================

# ==========================================
# Age vs Satisfaction Scatter Plot
# ==========================================

fig = px.scatter(
    filtered,
    x="age",
    y="satisfaction_score",
    color="Cluster",
    title="Age vs Satisfaction"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Dataset
# ==========================================

st.subheader("Buyer Data")

st.dataframe(filtered, use_container_width=True)

# ==========================================
# Download Button
# ==========================================

csv = filtered.to_csv(index=False)

st.download_button(
    "⬇ Download Buyer Segmentation Report",
    csv,
    "buyer_segmentation.csv",
    "text/csv"
)

st.success("Buyer Segmentation Dashboard Loaded Successfully ✅")