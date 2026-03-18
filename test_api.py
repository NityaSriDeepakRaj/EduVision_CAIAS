import requests
import json

url = "http://localhost:5000/api/tta/process"
payload = {
    "topic": "Newton",
    "subject": "physics"
}
headers = {
    "Content-Type": "application/json"
}

try:
    print("🚀 Sending request to backend...")
    response = requests.post(url, data=json.dumps(payload), headers=headers, timeout=60)
    print(f"📡 Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print("✅ Success! Keys received:", list(data.keys()))
        print("Summary length:", len(data.get('summary', '')))
    else:
        print("❌ Error:", response.text)
except Exception as e:
    print(f"🔥 Request failed: {e}")
