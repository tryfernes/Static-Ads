import os
import base64
import requests

API_KEY = os.getenv("GEMINI_API_KEY") or open(".env").read().split("=")[1].strip()

url = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict?key={API_KEY}"

payload = {
    "instances": [{"prompt": "a serene mountain lake at golden hour, photorealistic"}],
    "parameters": {"sampleCount": 1}
}

print("Sending request to Gemini Imagen 3...")
response = requests.post(url, json=payload)

if response.status_code == 200:
    data = response.json()
    img_b64 = data["predictions"][0]["bytesBase64Encoded"]
    with open("output.png", "wb") as f:
        f.write(base64.b64decode(img_b64))
    print("Success! Image saved as output.png")
else:
    print(f"Error {response.status_code}: {response.text}")
