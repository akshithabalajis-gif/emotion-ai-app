import streamlit as st
import matplotlib.pyplot as plt
from textblob import TextBlob
import time

st.set_page_config(page_title="EmotionSense AI", page_icon="🤖", layout="centered")
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0f172a;
        color: white;
    }
    h1, h2, h3 {
        color: #38bdf8;
        text-align: center;
    }
    textarea {
        background-color: #1e293b !important;
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🤖 EmotionSense AI")
st.subheader("AI-Powered Emotion Detection System")

st.write("Type a sentence and let AI analyze the emotion behind it.")
st.sidebar.title("📌 Project Details")
st.sidebar.write("Subject: Artificial Intelligence")
st.sidebar.write("Domain: Emotion Analysis using NLP")
st.sidebar.write("Tech: Python • Streamlit • NLP")
st.sidebar.write("Developer: Student AI Project")

user_input = st.text_area("💬 Enter text for emotion analysis")

if st.button("🔍 Analyze Emotion"):

    if user_input.strip() != "":

        with st.spinner("AI is analyzing the emotion..."):
            time.sleep(2)

        analysis = TextBlob(user_input)
        polarity = analysis.sentiment.polarity

        if polarity > 0.2:
            emotion = "😊 Happy"
            score = polarity
        elif polarity < -0.2:
            emotion = "😢 Sad"
            score = abs(polarity)
        else:
            emotion = "😐 Neutral"
            score = 0.5
        st.success(f"Detected Emotion: **{emotion}**")
        st.write("### Confidence Level")
        st.progress(int(score * 100))
        labels = ["Negative", "Neutral", "Positive"]
        values = [max(-polarity,0), 1-abs(polarity), max(polarity,0)]

        fig, ax = plt.subplots()
        ax.pie(values, labels=labels, autopct="%1.1f%%")
        st.pyplot(fig)

        st.write("### 🧠 AI Interpretation")
        if polarity > 0:
            st.info("The sentence expresses a positive emotional tone.")
        elif polarity < 0:
            st.info("The sentence expresses a negative emotional tone.")
        else:
            st.info("The sentence appears emotionally neutral.")

    else:
        st.warning("⚠ Please enter text before analyzing.")