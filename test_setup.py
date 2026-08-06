
import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()


def ask(model: str, **kwargs) -> None:
    response = completion(
        model=model,
        messages=[{"role": "user", "content": "Chỉ trả lời đúng một từ: OK"}],
        timeout=120,
        **kwargs,
    )

    text = response.choices[0].message.content or ""

    if not text.strip():
        raise RuntimeError("Model trả về nội dung rỗng")


def main() -> int:
    passed = True

    try:
        ask(
            "ollama/qwen2.5:3b",
            api_base="http://localhost:11434",
            max_tokens=32,
        )
        print("[PASS] Ollama")
    except Exception as error:
        print(f"[FAIL] Ollama: {error}")
        passed = False

    try:
        ask(
            os.getenv("GEMINI_MODEL", "gemini/gemini-3-flash-preview"),
            reasoning_effort="minimal",
            max_tokens=256,
        )
        print("[PASS] Gemini")
    except Exception as error:
        print(f"[FAIL] Gemini: {error}")
        passed = False

    print("[PASS] C0 setup" if passed else "[FAIL] C0 setup")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
