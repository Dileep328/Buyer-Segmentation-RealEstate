import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Cluster Insights",
    page_icon="📊",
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

st.title("📊 Cluster Insights Dashboard")

st.markdown("""
Analyze cluster characteristics generated using Machine Learning.
""")

st.divider()

# ==========================================
# Sidebar
# ==========================================

cluster = st.sidebar.selectbox(
    "Select Cluster",
    sorted(df["Cluster"].unique())
)

cluster_df = df[df["Cluster"] == cluster]

# ==========================================
# KPI Cards
# ==========================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Cluster", cluster)

c2.metric(
    "Total Buyers",
    len(cluster_df)
)

c3.metric(
    "Average Age",
    round(cluster_df["age"].mean(),2)
)

c4.metric(
    "Avg Satisfaction",
    round(cluster_df["satisfaction_score"].mean(),2)
)

st.divider()

# ==========================================
# Feature Means
# ==========================================

st.subheader("📈 Average Feature Values")

feature_means = cluster_df.drop(columns=["Cluster"]).mean()

feature_df = pd.DataFrame({
    "Feature": feature_means.index,
    "Average Value": feature_means.values
})

fig = px.bar(
    feature_df,
    x="Feature",
    y="Average Value",
    color="Average Value",
    title="Average Feature Values"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Radar Chart
# ==========================================

st.subheader("🎯 Cluster Profile")

top_features = [
    "age",
    "country",
    "region",
    "client_type",
    "loan_applied",
    "acquisition_purpose",
    "satisfaction_score"
]

radar = cluster_df[top_features].mean().reset_index()

radar.columns = ["Feature","Value"]

fig = px.line_polar(
    radar,
    r="Value",
    theta="Feature",
    line_close=True
)

fig.update_traces(fill="toself")

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Correlation Heatmap
# ==========================================

st.subheader("🔥 Correlation Matrix")

corr = cluster_df.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    aspect="auto"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Pair Scatter
# ==========================================

st.subheader("📍 Age vs Satisfaction")

fig = px.scatter(
    cluster_df,
    x="age",
    y="satisfaction_score",
    color="Cluster"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Boxplots
# ==========================================

left,right = st.columns(2)

with left:

    fig = px.box(
        cluster_df,
        y="age",
        title="Age Distribution"
    )

    st.plotly_chart(fig,use_container_width=True)

with right:

    fig = px.box(
        cluster_df,
        y="satisfaction_score",
        title="Satisfaction Distribution"
    )

    st.plotly_chart(fig,use_container_width=True)

# ==========================================
# Summary Table
# ==========================================

st.subheader("📋 Cluster Summary")

summary = cluster_df.describe().T

st.dataframe(
    summary,
    use_container_width=True
)

# ==========================================
# Download
# ==========================================

csv = cluster_df.to_csv(index=False)

st.download_button(
    "⬇ Download Cluster Report",
    csv,
    "cluster_report.csv",
    "text/csv"
)

st.success("Cluster Insights Generated Successfully ✅")