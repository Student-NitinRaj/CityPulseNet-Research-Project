# CityPulseNet 🏙️

**A Multi-Hybrid NLP Framework Combining Large Language Models, Graph Learning, Sentiment Analysis, and Explainable AI for Citizen Complaint Analytics.**

## Overview
CityPulseNet is an AI-powered dashboard that analyzes citizen complaints and social media sentiment. This repository contains the deployment of our advanced Ensemble Machine Learning model (Random Forest, XGBoost, Logistic Regression, Naive Bayes) combined with TF-IDF vectorization to classify text data with 98.8% accuracy.
app link:- https://citypulsenet-research-project-website.streamlit.app/
## Datasets Integrated
- 🗽 **NYC 311 Service Requests**
- 🌬️ **Chicago 311 Complaints**
- 🌁 **San Francisco 311 Cases**
- 🐦 **Sentiment140 (Twitter)**

## Tech Stack
- **Frontend:** Streamlit
- **Machine Learning:** Scikit-learn, XGBoost
- **NLP:** TF-IDF Vectorization
- **Data Processing:** Pandas, NumPy

## How to Run Locally
1. Clone this repository
2. Install dependencies: 
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit app: 
   ```bash
   streamlit run app.py
   ```
