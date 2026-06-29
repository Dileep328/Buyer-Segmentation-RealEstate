# 🏠 Machine Learning Based Buyer Segmentation & Investment Profiling for Real Estate Market Intelligence

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 📌 Project Overview

This project uses **Machine Learning clustering algorithms** to identify different buyer segments in the real estate market. By analyzing demographic information, financing patterns, customer satisfaction, and investment behavior, the system groups similar buyers into meaningful clusters.

The dashboard enables real estate companies to understand customer behavior and make data-driven marketing and investment decisions.

---

# 🎯 Problem Statement

Traditional real estate marketing treats every customer the same.

This leads to:

- Inefficient marketing campaigns
- Poor customer targeting
- Low conversion rates
- Generic investment recommendations
- Missed business opportunities

This project solves the problem using **Machine Learning based Buyer Segmentation**.

---

# 🎯 Objectives

- Perform data cleaning and preprocessing
- Encode categorical variables
- Scale numerical features
- Build buyer segments using K-Means Clustering
- Analyze buyer behavior
- Develop an interactive Streamlit dashboard
- Generate business insights

---

# 📊 Dataset Features

| Feature | Description |
|----------|-------------|
| client_id | Unique Client ID |
| client_type | Individual / Corporate |
| gender | Buyer Gender |
| country | Country of Residence |
| region | Geographic Region |
| date_of_birth | Customer DOB |
| acquisition_purpose | Investment / Personal |
| loan_applied | Loan Status |
| referral_channel | Customer Source |
| satisfaction_score | Customer Rating |

---

# 🧠 Machine Learning Workflow

## 1️⃣ Data Cleaning

- Missing Value Handling
- Duplicate Removal
- Data Validation

---

## 2️⃣ Feature Engineering

- Date of Birth → Age
- Label Encoding
- Feature Scaling

---

## 3️⃣ Machine Learning

- K-Means Clustering
- Cluster Evaluation
- Cluster Interpretation

---

## 4️⃣ Dashboard Development

Interactive Streamlit Dashboard

---

# 📈 Dashboard Modules

## 🏠 Home

- Project Overview
- KPI Cards
- Dataset Summary
- Buyer Overview

---

## 👥 Buyer Segmentation

- Cluster Distribution
- Age Analysis
- Satisfaction Analysis
- Correlation Heatmap

---

## 💰 Investment Behavior

- Loan Analysis
- Acquisition Purpose
- Client Type
- Referral Channel
- Cluster Summary

---

## 🌍 Geographic Analysis

- Country Analysis
- Region Analysis
- Geographic Features
- Cluster Comparison

---

## 📊 Cluster Insights

- Cluster Statistics
- Radar Chart
- Feature Analysis
- Correlation Matrix
- Cluster Profile

---

## ℹ️ About

- Project Description
- ML Workflow
- Technologies Used
- Business Benefits

---

# 🛠 Technologies Used

### Programming

- Python

### Libraries

- Pandas
- NumPy
- Scikit-Learn
- Plotly
- Streamlit
- Matplotlib
- Seaborn

### Tools

- VS Code
- Jupyter Notebook
- Git
- GitHub

---

# 📁 Project Structure

```
Buyer-Segmentation-RealEstate/

│── app.py

│── pages/
│   ├── 1_Home.py
│   ├── 2_Buyer_Segmentation.py
│   ├── 3_Investment_Behavior.py
│   ├── 4_Geographic_Analysis.py
│   ├── 5_Cluster_Insights.py
│   └── 6_About.py

│── data/
│   ├── raw/
│   └── processed/
│       └── clustered_dataset.csv

│── notebooks/
│   ├── 01_Data_Loading.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   ├── 03_EDA.ipynb
│   └── 04_Model_Building.ipynb

│── reports/

│── requirements.txt

│── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Buyer-Segmentation-RealEstate.git
```

Move inside project

```bash
cd Buyer-Segmentation-RealEstate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run app.py
```

---

# 📊 Machine Learning Algorithm

**K-Means Clustering**

Used for discovering hidden buyer groups based on customer characteristics.

Evaluation Methods

- Elbow Method
- Silhouette Score

---

# 📈 Business Insights

The project helps companies:

- Identify hidden buyer groups
- Improve customer targeting
- Optimize marketing campaigns
- Analyze financing behavior
- Improve customer satisfaction
- Support investment decisions

---

# 📷 Dashboard Preview

Home Dashboard

- KPI Cards
- Buyer Overview
- Customer Distribution

Buyer Segmentation

- Cluster Analysis
- Age Distribution
- Satisfaction Score

Investment Dashboard

- Loan Analysis
- Acquisition Purpose
- Client Insights

Geographic Analysis

- Country Analysis
- Region Analysis

Cluster Insights

- Cluster Statistics
- Feature Comparison
- Business Interpretation

---

# Future Improvements

- Hierarchical Clustering
- DBSCAN Clustering
- PCA Visualization
- SHAP Explainability
- Real-time Dashboard
- Database Integration
- Cloud Deployment
- AI-powered Recommendations

---

# 👨‍💻 Developer

**Dileep Maurya**

Data Science | Machine Learning | AI Enthusiast

---

# 📜 License

This project is developed for educational and portfolio purposes under the **Unified Mentor Internship Program**.

---

⭐ If you found this project useful, don't forget to **Star** the repository.