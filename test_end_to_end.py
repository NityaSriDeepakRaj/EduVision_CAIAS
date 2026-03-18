
import requests
import json
import time

url = "http://localhost:5000/api/tta/process"
payload = {
    "topic": "Newton's First Law",
    "subject": "physics"
}
headers = {
    "Content-Type": "application/json"
}

print("Calling /api/tta/process...")
response = requests.post(url, json=payload, headers=headers)
if response.ok:
    data = response.json()
    print("Process success!")
    print(f"Summary: {data.get('summary')[:50]}...")
    manim_code = data.get('manim_code')
    
    render_url = "http://localhost:5000/api/tta/render-video"
    render_payload = {
        "manim_code": manim_code,
        "topic": "Newton's First Law"
    }
    print("Calling /api/tta/render-video...")
    render_response = requests.post(render_url, json=render_payload, headers=headers)
    if render_response.ok:
        render_data = render_response.json()
        print(f"Render response: {render_data}")
        video_path = render_data.get('video_path')
        
        # Poll for video
        video_url = f"http://localhost:5000{video_path}"
        print(f"Polling {video_url}...")
        for i in range(20):
            v_res = requests.get(video_url)
            if v_res.ok:
                print(f"✅ Video ready! Size: {len(v_res.content)} bytes")
                break
            else:
                print(f"[{i}] Video not ready yet (404)...")
                time.sleep(5)
    else:
        print(f"Render failed: {render_response.text}")
else:
    print(f"Process failed: {response.text}")
