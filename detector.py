import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies():
    print("🧠 AI Brain: Loading data...")
    
    # 1. Load the data captured by the sniffer
    try:
        df = pd.read_csv("traffic.csv")
    except FileNotFoundError:
        print("❌ Error: traffic.csv not found. Run sniffer.py first!")
        return

    # 2. Prepare data for the AI (The AI only understands numbers)
    # We convert "TCP" to 1, "UDP" to 2, etc.
    df['protocol_num'] = df['protocol'].map({'TCP': 1, 'UDP': 2, 'OTHER': 0})
    
    # We will look at two features: Packet Length and Protocol Type
    features = df[['length', 'protocol_num']]

    # 3. Train the "Isolation Forest" Model
    # contamination=0.1 means "Assume about 10% of traffic is suspicious"
    model = IsolationForest(contamination=0.1, random_state=42)
    
    print("🌲 Training Isolation Forest model...")
    model.fit(features)

    # 4. Predict: -1 means Anomaly, 1 means Normal
    df['anomaly'] = model.predict(features)

    # 5. Show results
    anomalies = df[df['anomaly'] == -1]
    
    print("\n" + "="*40)
    print(f"🔍 SCAN COMPLETE: Found {len(anomalies)} anomalies")
    print("="*40)
    
    if len(anomalies) > 0:
        print(anomalies[['src_ip', 'dst_ip', 'protocol', 'length']])
    else:
        print("✅ No threats detected. Traffic looks normal.")

    # Save the results for the Agent to use later
    df.to_csv("traffic_analyzed.csv", index=False)

if __name__ == "__main__":
    detect_anomalies()