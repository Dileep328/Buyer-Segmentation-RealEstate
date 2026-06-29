import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Geographic Analysis",
    page_icon="🌍",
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

st.title("🌍 Geographic Buyer Analysis")
st.markdown("Analyze encoded geographic features across buyer clusters.")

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
c3.metric("Mean Country", round(filtered["country"].mean(), 2))
c4.metric("Mean Region", round(filtered["region"].mean(), 2))

st.divider()

# ==========================================
# Country Distribution
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="country",
        color="Cluster",
        nbins=30,
        title="Encoded Country Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="country",
        color="Cluster",
        title="Country Feature by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Region Distribution
# ==========================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered,
        x="region",
        color="Cluster",
        nbins=30,
        title="Encoded Region Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered,
        x="Cluster",
        y="region",
        color="Cluster",
        title="Region Feature by Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Scatter Plot
# ==========================================

st.subheader("Country vs Region")

fig = px.scatter(
    filtered,
    x="country",
    y="region",
    color="Cluster",
    hover_data=["age", "satisfaction_score"],
    title="Country vs Region"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Heatmap
# ==========================================

st.subheader("Correlation Heatmap")

geo = filtered[["country", "region", "Cluster"]]

corr = geo.corr()

fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    aspect="auto"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Cluster Summary
# ==========================================

st.subheader("Cluster-wise Geographic Summary")

summary = filtered.groupby("Cluster")[["country", "region"]].mean().round(2)

st.dataframe(summary, use_container_width=True)

# ==========================================
# Download
# ==========================================

csv = filtered.to_csv(index=False)

st.download_button(
    "⬇ Download Geographic Report",
    csv,
    "geographic_analysis.csv",
    "text/csv"
)

st.success("Geographic Analysis Completed Successfully ✅")