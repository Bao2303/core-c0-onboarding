# Core C0 Onboarding

Project thiết lập và xác minh môi trường phát triển, LLM local và API free cho Module C0.

## Công cụ đã cài

- Python 3.12.8 qua `uv`
- Node.js 24
- Git
- Docker
- ffmpeg
- Ollama
- VS Code + Continue
- LiteLLM
- python-dotenv
- Gemini API dự phòng

Kết quả kiểm tra phiên bản được lưu trong `check_env_output.txt`.

Có thể chạy lại bằng:

```bash
./check_env.sh
```

## Model đã kéo

```text
qwen2.5:3b
qwen2.5-coder:3b
nomic-embed-text:latest
```

Mục đích sử dụng:

- `qwen2.5:3b`: model chat local.
- `qwen2.5-coder:3b`: hỗ trợ viết và giải thích code.
- `nomic-embed-text`: tạo embedding cho RAG.

Máy hiện tại có RAM 8GB nên sử dụng model 3B thay cho
`qwen2.5:7b`.

## Cài môi trường Python

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install litellm python-dotenv
```

Tạo file `.env` từ file mẫu:

```bash
cp .env.example .env
```

Sau đó điền Gemini API key thật vào `.env`.

Không commit file `.env` lên GitHub.

## Chạy hello_llm.py

Đảm bảo Ollama đang chạy và model đã được tải:

```bash
ollama list
```

Kích hoạt môi trường Python:

```bash
source .venv/bin/activate
```

Chạy chương trình:

```bash
python hello_llm.py
```

Chương trình sử dụng LiteLLM để gọi model local:

```text
ollama/qwen2.5:3b
```

## Kiểm tra toàn bộ môi trường

```bash
python test_setup.py
```

Kết quả đạt:

```text
[PASS] Ollama
[PASS] Gemini
[PASS] C0 setup
```

## Khó khăn gặp phải

### Giới hạn RAM

Máy chỉ có RAM 8GB nên không phù hợp để chạy
`qwen2.5:7b` cùng lúc với VS Code, Docker và các ứng dụng khác.

Giải pháp là sử dụng `qwen2.5:3b` và `qwen2.5-coder:3b`.
Gemini Flash được dùng làm API dự phòng cho tác vụ dài hoặc phức tạp.

### Quản lý API key

Khi xóa `.env`, chương trình không thể gọi Gemini vì không còn
`GEMINI_API_KEY`.

Giải pháp là giữ `.env` trên máy nhưng thêm file này vào
`.gitignore`. Repo chỉ chứa `.env.example` và không chứa key thật.

### GitHub SSH

Public key ban đầu trên máy không trùng với key đã lưu trên GitHub,
dẫn đến lỗi `Permission denied (publickey)`.

Giải pháp là thêm đúng public key hiện tại vào tài khoản GitHub và
xác minh bằng:

```bash
ssh -T git@github.com
```
