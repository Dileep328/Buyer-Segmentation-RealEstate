import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Home",
    page_icon="🏠",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("data/processed/clustered_dataset.csv")

df = load_data()

# ==========================================
# TITLE
# ==========================================

st.title("🏠 Buyer Segmentation & Investment Profiling")

st.markdown("""
Welcome to the Machine Learning Based Buyer Segmentation Dashboard.

Use the sidebar to navigate through different business insights.
""")

st.divider()

# ==========================================
# KPI CARDS
# ==========================================

col1,col2,col3,col4=st.columns(4)

with col1:
    st.metric(
        "👥 Total Buyers",
        len(df)
    )

with col2:
    st.metric(
        "🌍 Countries",
        df["country"].nunique()
    )

with col3:
    st.metric(
        "📍 Regions",
        df["region"].nunique()
    )

with col4:
    st.metric(
        "⭐ Avg Satisfaction",
        round(df["satisfaction_score"].mean(),2)
    )

st.divider()

# ==========================================
# SECOND ROW
# ==========================================

col1,col2=st.columns(2)

with col1:

    country=df["country"].value_counts().reset_index()

    country.columns=["Country","Buyers"]

    fig=px.bar(
        country,
        x="Country",
        y="Buyers",
        color="Buyers",
        title="Country Wise Buyers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    region=df["region"].value_counts().reset_index()

    region.columns=["Region","Buyers"]

    fig=px.bar(
        region,
        x="Region",
        y="Buyers",
        color="Buyers",
        title="Region Wise Buyers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ==========================================
# THIRD ROW
# ==========================================

col1,col2=st.columns(2)

with col1:

    fig=px.pie(
        df,
        names="client_type",
        title="Client Type Distribution",
        hole=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig=px.pie(
        df,
        names="acquisition_purpose",
        title="Acquisition Purpose",
        hole=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ==========================================
# FOURTH ROW
# ==========================================

col1,col2=st.columns(2)

with col1:

    fig=px.histogram(
        df,
        x="satisfaction_score",
        nbins=10,
        title="Customer Satisfaction Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    loan=df["loan_applied"].value_counts().reset_index()

    loan.columns=["Loan Applied","Count"]

    fig=px.bar(
        loan,
        x="Loan Applied",
        y="Count",
        color="Loan Applied",
        title="Loan Application Status"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ==========================================
# DATA PREVIEW
# ==========================================

st.subheader("📋 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True
)

# ==========================================
# DOWNLOAD BUTTON
# ==========================================

csv=df.to_csv(index=False)

st.download_button(
    label="⬇ Download Dataset",
    data=csv,
    file_name="buyer_segmentation.csv",
    mime="text/csv"
)

st.divider()

st.success("Dashboard Loaded Successfully ✅")