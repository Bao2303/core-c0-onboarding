# Core C0 Onboarding

Project xác minh môi trường phát triển, LLM local và API free.

## Công cụ đã cài

- Python 3.12 qua uv
- Node.js 24
- Git
- Docker
- ffmpeg
- Ollama
- VS Code + Continue
- LiteLLM
- python-dotenv

## Model

- Chat local: `qwen2.5:3b`
- Coding local: `qwen2.5-coder:3b`
- Embedding: `nomic-embed-text`
- API dự phòng: Gemini Flash
  Máy có RAM 8GB nên sử dụng model 3B thay cho `qwen2.5:7b`
  để tránh thiếu bộ nhớ.

## Cài môi trường

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install litellm python-dotenv
```
