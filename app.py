import streamlit as st
import joblib
import pandas as pd
import os

# App ka Title aur Icon
st.set_page_config(page_title="CityPulseNet AI", page_icon="🏙️", layout="wide")

# Sidebar for Project Info
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3061/3061341.png", width=100)
    st.title("CityPulseNet")
    st.write("This AI is trained on **4 Massive Datasets**:")
    st.success("🗽 NYC 311 Requests")
    st.info("🌬️ Chicago 311 Complaints")
    st.warning("🌁 SF 311 Cases")
    st.error("🐦 Twitter Sentiment140")
    st.markdown("---")
    st.write("Built with: Ensemble Learning (RF, XGB, LR, NB)")

# Main UI
st.title("🏙️ CityPulseNet AI Predictor Dashboard")
st.write("Enter any complaint, sentence, or tweet below to see our AI predict its origin!")

# Cache use karne se model fast load hoga
@st.cache_resource
def load_models():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model = joblib.load(os.path.join(base_dir, 'CityPulseNet_Ensemble_Model.pkl'))
    tfidf = joblib.load(os.path.join(base_dir, 'CityPulseNet_TFIDF_Vectorizer.pkl'))
    le = joblib.load(os.path.join(base_dir, 'CityPulseNet_LabelEncoder.pkl'))
    return model, tfidf, le

# Models Load Karein
try:
    model, tfidf, le = load_models()
except Exception as e:
    st.error("Error loading models.")
    st.stop()

col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_area("✍️ Enter a complaint or sentence here:", placeholder="e.g., Blocked driveway at main street...", height=150)
    
    if st.button("🚀 Predict Origin", type="primary", use_container_width=True):
        if user_input.strip() == "":
            st.warning("Please enter some text first!")
        else:
            with st.spinner("AI is analyzing the text..."):
                text_vector = tfidf.transform([user_input])
                pred_number = model.predict(text_vector)[0]
                prediction = le.inverse_transform([pred_number])[0]
                
                # Get probabilities
                probs = model.predict_proba(text_vector)[0]
                prob_df = pd.DataFrame({'City': le.classes_, 'Confidence': probs * 100})
                prob_df = prob_df.sort_values(by='Confidence', ascending=False)
                
                st.markdown(f"### 🎯 Predicted Source: **{prediction}**")
                
                if prediction == "NYC":
                    st.success("🗽 This looks like a complaint from New York City!")
                elif prediction == "Chicago":
                    st.info("🌬️ This looks like a complaint from Chicago!")
                elif prediction == "San Francisco":
                    st.warning("🌁 This looks like a complaint from San Francisco!")
                elif prediction == "Twitter":
                    st.error("🐦 This looks like a casual conversation or tweet from Twitter!")
                
                st.markdown("---")
                st.subheader("📊 AI Confidence Breakdown")
                st.bar_chart(prob_df.set_index('City'))

with col2:
    st.markdown("### 💡 Try these examples:")
    if st.button("Loud music from neighbor"):
        st.info("Type: 'Noise - Residential' to see NYC prediction!")
    if st.button("Pothole issue"):
        st.info("Type: 'Pothole in street' to see Chicago prediction!")
    if st.button("Happy tweet"):
        st.info("Type: 'Feeling great today!' to see Twitter prediction!")