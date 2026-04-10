import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")
print("KEY:", api_key[:10] + "..." if api_key else "沒讀到")

client = genai.Client(api_key=api_key)

for model in client.models.list():
    print(model.name)