import sys, os
from dotenv import load_dotenv

# Load env vars
load_dotenv()

sys.path.append(os.path.join(os.getcwd(), 'gesture'))
from tta import summarize_topic

try:
    print("Testing summary generation...")
    result = summarize_topic("Gravity")
    print("\n--- RESULT ---")
    print(result)
    print("--- END ---")
except Exception as e:
    print(f"Error: {e}")
