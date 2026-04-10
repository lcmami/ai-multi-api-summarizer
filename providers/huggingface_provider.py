import os
import requests

def hf_summary(text: str) -> str:
    hf_api_key = os.getenv("HF_API_KEY")
    if not hf_api_key:
        raise ValueError("找不到 HF_API_KEY")

    url = "https://router.huggingface.co/v1/chat/completions"
    print("HF URL =", url)

    headers = {
        "Authorization": f"Bearer {hf_api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "messages": [
            {
                "role": "user",
                "content": f"""請將以下內容整理成繁體中文重點摘要，
用 3 到 5 點條列式呈現，內容要清楚、精簡：

{text}"""
            }
        ],
        "max_tokens": 300
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        raise Exception(f"HF API 錯誤: {response.status_code} {response.text}")

    data = response.json()

    try:
        return data["choices"][0]["message"]["content"]
    except Exception:
        raise Exception(f"Hugging Face 回傳格式異常: {data}")