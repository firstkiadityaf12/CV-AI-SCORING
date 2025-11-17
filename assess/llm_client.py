import os, requests, json

GROK_API_KEY = os.getenv("GROQ_API_KEY")
GROK_API_URL = "https://api.groq.com/openai/v1/chat/completions"

def call_llm(prompt: str):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROK_API_KEY}",
    }

    payload = {
        # FIX 2: Ganti nama model ke yang didukung Groq
        "model": "openai/gpt-oss-120b", 
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    resp = requests.post(GROK_API_URL, headers=headers, json=payload)
    resp.raise_for_status()

    data = resp.json()

    # Extract text output
    output = data["choices"][0]["message"]["content"]

    # Try parse JSON
    try:
        return json.loads(output)
    except:
        return {"raw_output": output}
