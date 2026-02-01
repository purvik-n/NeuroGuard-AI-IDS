from google import genai
import os

# 🔴 PASTE YOUR API KEY HERE 👇
API_KEY = "AIzaSyCWvVQ7fcsJlEHeJCmNCbPTu_xGmBGrbAk"

client = genai.Client(api_key=API_KEY)

print("🔍 Checking which models are available for you...")

try:
    # This asks Google: "List everything I can use"
    for m in client.models.list():
        # We only care about models that can "generateContent" (chat)
        if "generateContent" in m.supported_actions:
            print(f"✅ AVAILABLE: {m.name}")
            
except Exception as e:
    print(f"❌ Error: {e}")