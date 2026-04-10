import os
import requests

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def openrouter_summary(text: str) -> str:
    if not OPENROUTER_API_KEY:
        raise ValueError("找不到 OPENROUTER_API_KEY")

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openrouter/free",
        "messages": [
            {
                "role": "user",
                "content": f"請將以下內容整理成繁體中文重點摘要，用 3 到 5 點條列式呈現，內容要清楚、精簡：\n{text}"
            }
        ]
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        raise Exception(f"OpenRouter API 錯誤: {response.status_code} {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"]