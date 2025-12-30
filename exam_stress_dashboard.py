import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Exam Stress Dashboard", layout="wide")
st.title("🧠 Exam Stress Self-Assessment Tool")
st.markdown("**Disclaimer:** For self-assessment only. Not a medical diagnosis.")

# ---------- USER INPUT ----------
st.header("1️⃣ Your Information")
name = st.text_input("Enter your name")
exam = st.text_input("Enter exam name (Semester / Board / Competitive)")

st.header("2️⃣ Rate Yourself (1 = Low, 5 = High)")

# Fixed sliders with unique keys
sleep = st.slider("Sleep quality before exams", 1, 5, 3, key="sleep")
focus = st.slider("Ability to focus while studying", 1, 5, 3, key="focus")
anxiety = st.slider("Level of exam-related anxiety", 1, 5, 3, key="anxiety")
confidence = st.slider("Confidence in preparation", 1, 5, 3, key="confidence")
exhaustion = st.slider("Mental exhaustion during exam period", 1, 5, 3, key="exhaustion")

# ---------- SUBMIT BUTTON ----------
if st.button("Submit"):

    # ---------- CALCULATE STRESS ----------
    weights = [2, 2, 3, 2, 3]
    scores = [sleep, focus, anxiety, confidence, exhaustion]
    total_score = sum([w*s for w,s in zip(weights,scores)])
    max_score = sum([w*5 for w in weights])
    stress_percent = round((total_score / max_score)*100, 2)

    # ---------- CLASSIFY STRESS ----------
    if stress_percent <= 35:
        level = "LOW"
        color = "green"
        advice = "✅ Keep a balanced schedule. Maintain good sleep and study habits."
    elif stress_percent <= 65:
        level = "MODERATE"
        color = "yellow"
        advice = "⚠ Try short breaks, light exercise, and mindfulness techniques."
    else:
        level = "HIGH"
        color = "red"
        advice = "🚨 Take immediate steps to reduce stress: consult a mentor, rest well, avoid overloading."

    # ---------- RISK DETECTION ----------
    risk_flags = []
    if sleep >= 4 and exhaustion >= 4:
        risk_flags.append("Burnout Risk")
    if anxiety >= 4 and focus >= 4:
        risk_flags.append("High Anxiety Risk")
    if confidence <= 2 and exhaustion >= 4:
        risk_flags.append("Preparation Fatigue Risk")

    # ---------- SHOW RESULT ----------
    st.header("3️⃣ Assessment Result")
    st.markdown(f"**Stress Level:** <span style='color:{color};font-size:20px'>{level}</span>", unsafe_allow_html=True)
    st.markdown(f"**Stress Percentage:** {stress_percent}%")
    st.info(advice)

    if risk_flags:
        st.warning("⚠ Identified Risks: " + ", ".join(risk_flags))
    else:
        st.success("No critical risk indicators detected.")

    # ---------- SAVE DATA ----------
    file_path = "stress_data.csv"
    data = {
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Name": [name],
        "Exam": [exam],
        "StressPercentage": [stress_percent],
        "Level": [level],
        "Risks": [", ".join(risk_flags) if risk_flags else "None"]
    }
    df_new = pd.DataFrame(data)

    if os.path.exists(file_path):
        df_existing = pd.read_csv(file_path)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_combined = df_new

    df_combined.to_csv(file_path, index=False)
    st.success("✅ Assessment saved!")

    # ---------- TREND VISUALIZATION ----------
    df_user = df_combined[(df_combined["Name"] == name) & (df_combined["Exam"] == exam)]
    if len(df_user) >= 2:
        st.subheader("📈 Stress Trend Over Time")
        plt.figure(figsize=(8, 4))
        plt.plot(pd.to_datetime(df_user["Date"]), df_user["StressPercentage"], marker='o', color=color)
        plt.title(f"Stress Trend for {name} ({exam})")
        plt.xlabel("Date")
        plt.ylabel("Stress Percentage")
        plt.ylim(0, 100)
        plt.grid(True)
        st.pyplot(plt)

    # ---------- AVERAGE COMPARISON ----------
    st.subheader("📊 Comparison with Overall Average")
    df_exam = df_combined[df_combined["Exam"] == exam]
    avg_stress = df_exam["StressPercentage"].mean()
    st.bar_chart(pd.DataFrame({
        "You": [stress_percent],
        "Average": [round(avg_stress, 2)]
    }, index=["Stress Percentage"]))


