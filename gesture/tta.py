from openai import OpenAI # type: ignore
import subprocess, threading, re, os, time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# Try to import playsound, fallback to a silent stub
try:
    from playsound import playsound # type: ignore
except ImportError:
    pass

def playsound(file):
    print(f"⚠️ Audio playback disabled on server. Audio file saved: {file}")

# Try importing gTTS
try:
    from gtts import gTTS # type: ignore
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False
    print("⚠️ gTTS not available. Install it with: pip install gTTS")

# ===========================
# 🔑 API CONFIG
# ===========================

API_KEY = os.environ.get("GROQ_API_KEY")

MODEL = "moonshotai/kimi-k2-instruct-0905"

try:
    print(f"🚀 Initializing Groq client with model: {MODEL}")
    client = OpenAI(api_key=API_KEY, base_url="https://api.groq.com/openai/v1") if API_KEY else None
    if client:
        print("✅ Groq client initialized successfully.")
    else:
        print("⚠️ Groq client initialization failed: API_KEY is missing.")
except Exception as e:
    print(f"⚠️ OpenAI client setup failed: {e}")
    client = None

# ===========================
# 🧹 CLEAN GENERATED CODE
# ===========================
def clean_code(code):
    # Fix dangerous Manim patterns
    code = code.replace("FadeOut(VGroup(*self.mobjects))", "FadeOut(*self.mobjects)")
    code = code.replace("VGroup(*self.mobjects)", "*self.mobjects")

    # Remove markdown formatting if any
    code = code.replace("```python", "").replace("```", "").strip()

    return code

# ===========================
# 🤖 GENERATE MANIM CODE
# ===========================
def generate_manim_code(topic):
    topic_safe = topic.replace("'", "\\'")
    fallback_code = f"""from manim import *

class AutoTeach(Scene):
    def construct(self):
        title = Text('Topic: {topic_safe}')
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
"""
    if not client:
        return fallback_code
        
    prompt = f"""
Generate a HIGH-QUALITY Manim Community Edition (v0.19+) script to teach: {topic}

GOAL:
- Create a DETAILED, ENGAGING educational video (~60–90 seconds long)
- The output should feel like a PROFESSIONAL YouTube explainer

STRICT RULES:
- Use ONLY valid Manim CE methods (no fake functions)
- DO NOT use point_at_angle or any invalid APIs
- Use objects like: Text, MathTex, Line, Arrow, Dot, Circle, Square, VGroup

VIDEO LENGTH:
- MUST include enough steps and animations to last at least 60 seconds
- Use multiple self.wait(1 to 2 seconds) pauses
- Do NOT rush explanation

STRUCTURE:
1. Strong title (2–3 sec)
2. Concept introduction (simple explanation)
3. STEP-BY-STEP detailed animation
4. Final summary

FOR ALGORITHMS (VERY IMPORTANT):
- Show FULL step-by-step execution
- Example: Bubble Sort
    - Show array visually (using squares or numbers)
    - Compare elements one by one
    - Highlight comparisons
    - Animate swaps clearly
    - Repeat for multiple passes
- DO NOT skip steps
- Make every comparison visible

VISUAL STYLE:
- Keep layout clean (no overlap)
- Use spacing: next_to, shift, to_edge
- Highlight active elements (scale/color change)

FLOW CONTROL:
- Smooth transitions
- Remove old elements using FadeOut(*self.mobjects) OR update intelligently

ANIMATION RULES:
- Use: Write, Create, FadeIn, FadeOut, Transform
- Use Transform for swaps or changes
- Keep animations meaningful

ENGAGEMENT:
- Build concept gradually
- Focus viewer attention using movement and highlighting

REQUIRED:
- MUST include: class AutoTeach(Scene)
- MUST start with: from manim import *

IMPORTANT:
- Code MUST run without errors
- No overlapping objects
- No clutter
- No invalid methods

Output ONLY Python code.
"""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )

        code = response.choices[0].message.content.strip()
        return clean_code(code)
    except Exception as e:
        print(f"Error generating manim code: {e}")
        # Valid fallback Manim script
        topic_safe = topic.replace("'", "\\'")
        return f"""from manim import *

class AutoTeach(Scene):
    def construct(self):
        title = Text('Topic: {topic_safe}')
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
"""

# ===========================
# 🧠 SUMMARY
# ===========================
def summarize_topic(topic):
    if not client:
        return f"Summary of {topic}: OpenAI client not configured or API key missing."
        
    prompt = f"Summarize the concept '{topic}' in 100 words in a simple narration style."
    
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error generating summary: {e}")
        return f"This is a fallback summary for the topic: {topic}. Since the API key is not configured, we provide this dummy text to ensure the frontend works correctly."

# ===========================
# 📝 MCQ Question Generator
# ===========================
def generate_questions(topic):
    if not client:
        return f"1) Error generating questions for {topic}?\nA) Yes\nB) No\nC) Maybe\nD) OK\nAnswer: A"
        
    prompt = f"""
Create 3 MCQ questions about '{topic}'.
Format EXACTLY like this:

1) Question text?
A) Option
B) Option
C) Option
D) Option
Answer: X

2) ...
(Continue same format)
"""
    try:
        res = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        return res.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error generating questions: {e}")
        return f"""1) What is {topic}?
A) A concept
B) A food
C) An animal
D) A place
Answer: A

2) How do you study {topic}?
A) Reading
B) Sleeping
C) Eating
D) Running
Answer: A

3) Is {topic} interesting?
A) Yes
B) No
C) Maybe
D) I don't know
Answer: A"""

# ===========================
# 🔊 TEXT → SPEECH
# ===========================
def text_to_speech(text, filename):
    print("\n🔊 Generating speech...")
    
    # A tiny valid MP3 base64 string (silence)
    tiny_mp3_b64 = "SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU5LjE2LjEwMAAAAAAAAAAAAAAA//OEAAAAAAAAAAAAAAAAAAAAAAAASW5mbwAAAA8AAAAEAAABIwCAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAv7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+/v7+//OEAAQAAAAAAMQA0AAAAAAACQAAAAAAAAAAAAAAAP/zQAEAAAAAAEQANAAAAAAABEEAAAAAAAAAAAAAAAA//NAAQAAAAAARAA0AAAAAAAEQQAAAAAAAAAAAAAAAP/zQAEAAAAAAEQANAAAAAAABEEAAAAAAAAAAAAAAAA"
    import base64
    
    if not GTTS_AVAILABLE:
        print("⚠️ gTTS not available. Creating silent audio file.")
        with open(filename, "wb") as f:
            try:
                # Add padding if needed
                padded_b64 = tiny_mp3_b64 + "=" * ((4 - len(tiny_mp3_b64) % 4) % 4)
                f.write(base64.b64decode(padded_b64))
            except Exception as e:
                print(f"Failed to decode base64 dummy audio: {e}")
        return
        
    try:
        tts = gTTS(text=text, lang="en", slow=False)
        tts.save(filename)
        print(f"🎧 Audio saved as: {filename}")
    except Exception as e:
        print(f"⚠️ Error generating audio: {e}")
        # Create dummy silent fallback
        with open(filename, "wb") as f:
            try:
                # Add padding if needed
                padded_b64 = tiny_mp3_b64 + "=" * ((4 - len(tiny_mp3_b64) % 4) % 4)
                f.write(base64.b64decode(padded_b64))
            except Exception as ex:
                print(f"Failed to decode base64 dummy audio: {ex}")
        return

# ===========================
# 🎬 MANIM RENDER FUNCTION
# ===========================
def render_video(topic):
    print(f"\n🎬 Rendering video for topic: {topic}")

    manim_code = generate_manim_code(topic)
    if not manim_code or manim_code.strip().startswith("# Error"):
        print("❌ Failed to generate valid Manim code.")
        return False

    # Extract class name from code
    class_match = re.search(r"class\s+(\w+)\s*\((?:Scene|MovingCameraScene|ThreeDScene|LinearTransformationScene)", manim_code)
    class_name = class_match.group(1) if class_match else "AutoTeach"
    
    safe_topic = re.sub(r"[^A-Za-z0-9_]", "_", topic)
    filename = safe_topic + ".py"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(manim_code)

    print(f"✅ Manim script saved to: {filename}")
    print(f"🚀 Rendering class: {class_name}...")

    import sys
    python_cmd = sys.executable
    # Use -ql for low quality (fast) and -v WARNING to reduce noise
    cmd = f'"{python_cmd}" -m manim -ql -v WARNING "{filename}" {class_name}'
    
    print(f"🔧 Command: {cmd}")
    
    try:
        # Use Popen to run in background
        subprocess.Popen(cmd, shell=True)
        return True
    except Exception as e:
        print(f"❌ Error starting Manim: {e}")
        return False