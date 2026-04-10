import os
from google import genai

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def gemini_summary(text: str) -> str:
    if not GEMINI_API_KEY:
        raise ValueError("找不到 GEMINI_API_KEY")

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
請將以下內容整理成繁體中文重點摘要，
用 3 到 5 點條列式呈現，內容要清楚、精簡：

{text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text