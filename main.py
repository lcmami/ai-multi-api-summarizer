import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

from dotenv import load_dotenv
load_dotenv(override=True)

from providers.huggingface_provider import hf_summary
from providers.gemini_provider import gemini_summary
from providers.openrouter_provider import openrouter_summary

PROVIDERS = [
    ("Hugging Face", hf_summary),
    ("Gemini", gemini_summary),
    ("OpenRouter", openrouter_summary),
]

print("=== AI 多 API 文字摘要工具 ===")
print("請輸入一段文字，輸入 exit 可離開。")

while True:
    user_input = input("\n請貼上要摘要的文字：\n").strip()

    if user_input.lower() == "exit":
        print("程式結束。")
        break

    if not user_input:
        print("⚠️ 請不要輸入空白內容。")
        continue

    for name, func in PROVIDERS:
        try:
            print(f"\n🔄 嘗試使用 {name}...")
            result = func(user_input)
            print(f"\n✅ {name} 摘要成功")
            print("\n=== AI 摘要結果 ===")
            print(result)
            break
        except Exception as e:
            print(f"❌ {name} 失敗：{e}")
    else:
        print("❌ 所有 API 都失敗，請稍後再試。")