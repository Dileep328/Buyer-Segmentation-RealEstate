import streamlit as st

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)

# ==========================================
# Title
# ==========================================

st.title("ℹ️ About This Project")

st.markdown("""
# Machine Learning Based Buyer Segmentation & Investment Profiling
### Real Estate Market Intelligence
""")

st.divider()

# ==========================================
# Project Overview
# ==========================================

st.header("📌 Project Overview")

st.write("""
This project applies **Machine Learning Clustering Algorithms**
to identify different categories of real estate buyers based on
their demographic profile, investment behavior, financing pattern,
and geographic location.

The objective is to help real estate companies understand customer
segments and make data-driven marketing and investment decisions.
""")

st.divider()

# ==========================================
# Business Problem
# ==========================================

st.header("🎯 Business Problem")

st.info("""
Traditional marketing treats every buyer the same.

This project identifies hidden customer groups that help companies:

• Improve customer targeting

• Optimize marketing campaigns

• Understand investment behavior

• Personalize recommendations

• Increase business revenue
""")

st.divider()

# ==========================================
# Dataset
# ==========================================

st.header("📊 Dataset Features")

st.table({
    "Feature":[
        "Client ID",
        "Client Type",
        "Gender",
        "Country",
        "Region",
        "Age",
        "Acquisition Purpose",
        "Loan Applied",
        "Referral Channel",
        "Satisfaction Score"
    ]
})

st.divider()

# ==========================================
# Machine Learning Workflow
# ==========================================

st.header("🤖 Machine Learning Pipeline")

st.markdown("""
### Data Cleaning

- Missing Value Handling

- Duplicate Removal

- Data Validation

---

### Feature Engineering

- Date of Birth → Age

- Encoding Categorical Features

- Feature Scaling

---

### Machine Learning

- K-Means Clustering

- Optimal Cluster Selection

- Cluster Interpretation

---

### Dashboard

- Buyer Segmentation

- Investment Behavior

- Geographic Analysis

- Cluster Insights

""")

st.divider()

# ==========================================
# Technologies
# ==========================================

st.header("🛠️ Technologies Used")

col1,col2,col3=st.columns(3)

with col1:

    st.success("""
Python

Pandas

NumPy

Scikit-Learn
""")

with col2:

    st.success("""
Plotly

Matplotlib

Seaborn

Jupyter Notebook
""")

with col3:

    st.success("""
Streamlit

Git

GitHub

VS Code
""")

st.divider()

# ==========================================
# Business Benefits
# ==========================================

st.header("📈 Business Impact")

st.write("""
This solution helps real estate companies:

✅ Identify valuable customer segments

✅ Improve investment targeting

✅ Understand financing behavior

✅ Optimize customer acquisition

✅ Improve marketing ROI

✅ Support strategic business decisions
""")

st.divider()

# ==========================================
# Dashboard Features
# ==========================================

st.header("📊 Dashboard Modules")

st.write("""
🏠 Home

👥 Buyer Segmentation

💰 Investment Behavior

🌍 Geographic Analysis

📊 Cluster Insights

ℹ️ About Project
""")

st.divider()

# ==========================================
# Developer
# ==========================================

st.header("👨‍💻 Developer")

st.markdown("""
**Name:** Dileep Maurya

**Role:** Data Science & Machine Learning Enthusiast

**Project:** Buyer Segmentation and Investment Profiling for Real Estate Market Intelligence

**Organization:** Unified Mentor

""")

st.divider()

# ==========================================
# Footer
# ==========================================

st.success("Project Developed using Machine Learning & Streamlit")

st.caption("© 2026 Dileep Maurya | Unified Mentor Project")