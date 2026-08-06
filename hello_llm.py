
import os

from dotenv import load_dotenv
from litellm import completion

load_dotenv()

try:
    response = completion(
        model=os.getenv("LOCAL_MODEL", "ollama/qwen2.5:3b"),
        api_base=os.getenv("OLLAMA_API_BASE", "http://localhost:11434"),
        messages=[
            {
                "role": "user",
                "content": "Viết một câu chào ngắn bằng tiếng Việt.",
            }
        ],
        max_tokens=64,
        timeout=120,
    )

    text = response.choices[0].message.content

    if not text or not text.strip():
        raise RuntimeError("Model trả về nội dung rỗng")

    print(text.strip())
    print("[PASS] Gọi được Ollama local")

except Exception as error:
    print(f"[FAIL] Ollama local: {error}")
    raise SystemExit(1)
