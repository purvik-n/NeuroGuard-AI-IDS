from google import genai
import pandas as pd
import os

# --- CONFIGURATION ---
# 🔴 PASTE YOUR API KEY HERE 👇
API_KEY = "AIzaSyCWvVQ7fcsJlEHeJCmNCbPTu_xGmBGrbAk"

# Connect to the New Client
client = genai.Client(api_key=API_KEY)

def analyze_anomaly():
    print("🤖 Agent: Reading anomaly data...")
    
    # 1. Load the data
    try:
        df = pd.read_csv("traffic_analyzed.csv")
    except FileNotFoundError:
        print("❌ Error: Run detector.py first!")
        return

    # 2. Filter for Anomalies
    anomalies = df[df['anomaly'] == -1]
    
    if len(anomalies) == 0:
        print("✅ Agent: No anomalies found.")
        return

    # 3. Pick the first threat
    threat = anomalies.iloc[0]
    print(f"⚠️  Agent: Analyzing suspicious packet from {threat['src_ip']}...")

    # 4. The Prompt
    prompt = f"""
    You are a Cybersecurity Expert.
    Analyze this network packet:
    - Source IP: {threat['src_ip']}
    - Protocol: {threat['protocol']}
    - Size: {threat['length']} bytes
    
    Is this dangerous? (Keep it short).
    """
    
    # 5. Ask Gemini (New Syntax)
    try:
        response = client.models.generate_content(
            model="gemini-flash-latest", 
            contents=prompt
        )
        
        print("\n" + "*"*50)
        print("🕵️  GEMINI REPORT")
        print("*"*50)
        print(response.text)
        print("*"*50)

    except Exception as e:
        print(f"❌ API Error: {e}")
if __name__ == "__main__":
    analyze_anomaly()