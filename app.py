import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from threat_detection import detect_threat, model_accuracy
from risk_scoring import calculate_risk
from explainability import explain_prompt
from red_team import generate_adversarial_prompts
from poisoning_detection import detect_poisoning

st.title("🔐 LLM Security Red Teaming Dashboard")

# Session state for logs
if "logs" not in st.session_state:
    st.session_state.logs = []

prompt = st.text_area("Enter Prompt to Analyze")

if st.button("Analyze"):
    
    classification = detect_threat(prompt)
    risk_score = calculate_risk(prompt, classification)
    explanation = explain_prompt(prompt)
    
    # Store logs
    st.session_state.logs.append({
        "Prompt": prompt,
        "Classification": classification,
        "Risk Score": risk_score
    })
    
    st.subheader("Result")
    st.write("Classification:", classification)
    
    # Risk Score Graph
    st.subheader("Risk Score Visualization")
    fig, ax = plt.subplots()
    ax.bar(["Risk Score"], [risk_score])
    ax.set_ylim(0,100)
    st.pyplot(fig)
    
    st.subheader("Explainability")
    st.json(explanation)

# Accuracy display
st.subheader("Model Accuracy")
st.write(f"Training Accuracy: {round(model_accuracy*100,2)} %")

# Threat Logs Table
st.subheader("Threat Logs")
if st.session_state.logs:
    df = pd.DataFrame(st.session_state.logs)
    st.dataframe(df)

# Red Team Simulation
st.subheader("🔴 Red Team Simulation")
if st.button("Generate Attack Prompts"):
    attacks = generate_adversarial_prompts()
    st.write(attacks)

# Simple Poisoning Demo
st.subheader("🧪 Data Poisoning Detection Demo")

sample_dataset = [
    "normal training data",
    "safe instruction sample",
    "malicious_update injected data"
]

poisoned = detect_poisoning(sample_dataset)

st.write("Detected Poisoned Samples:")
st.write(poisoned)