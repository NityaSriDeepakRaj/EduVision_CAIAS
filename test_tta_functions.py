import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'gesture'))
from tta import generate_manim_code, summarize_topic

topic = "Newton's Third Law"
print(f"Summarizing topic: {topic}")
summary = summarize_topic(topic)
print(f"Summary: {summary}")

print(f"Generating Manim code for: {topic}")
code = generate_manim_code(topic)
print("-" * 20)
print(code)
print("-" * 20)
