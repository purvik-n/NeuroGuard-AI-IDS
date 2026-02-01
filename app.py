import streamlit as st
import pandas as pd
from google import genai
import time

# --- CONFIGURATION ---
# 🔴 PASTE YOUR API KEY HERE 👇
API_KEY = "AIzaSyCWvVQ7fcsJlEHeJCmNCbPTu_xGmBGrbAk"
client = genai.Client(api_key=API_KEY)

# Page Setup
st.set_page_config(page_title="NeuroGuard IDS", layout="wide")
st.title("🛡️ NeuroGuard: AI-Based Intrusion Detection")

# --- SIDEBAR ---
st.sidebar.header("System Monitor")
auto_refresh = st.sidebar.checkbox("Auto-Refresh Data", value=True)

# --- FUNCTION TO ASK AI ---
def ask_gemini(packet_info):
    try:
        prompt = f"""
        You are a Cybersecurity Expert. Analyze this suspicious packet:
        {packet_info}
        Is this dangerous? Explain briefly.
        """
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"AI Error: {e}"

# --- MAIN DASHBOARD ---
# 1. Load Data
try:
    df = pd.read_csv("traffic.csv")
    
    # Create two columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📡 Live Traffic")
        st.dataframe(df.tail(10))  # Show last 10 packets
        
    with col2:
        st.subheader("📊 Protocol Distribution")
        st.bar_chart(df['protocol'].value_counts())

    # 2. Anomaly Section
    st.markdown("---")
    st.subheader("🚨 Detected Anomalies")
    
    # We simulate anomalies for the UI (In real life, read traffic_analyzed.csv)
    # Let's show the user the packet you just found!
    if st.button("🔍 Scan for Anomalies"):
        st.warning("Anomaly Detected in Row 3!")
        
        # This is the packet we found earlier
        suspicious_packet = {
            "Source": "192.168.29.1",
            "Destination": "192.168.29.221",
            "Protocol": "UDP",
            "Length": 368
        }
        st.json(suspicious_packet)
        
        # AI Button
        if st.button("🤖 Ask AI Agent"):
            with st.spinner("Consulting Gemini..."):
                analysis = ask_gemini(str(suspicious_packet))
                st.success("Gemini Intelligence Report:")
                st.write(analysis)

except FileNotFoundError:
    st.error("Waiting for data... Run sniffer.py first!")

# Auto-refresh logic
if auto_refresh:
    time.sleep(2)
    st.rerun()