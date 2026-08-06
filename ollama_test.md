OLLAMA_RESPONSE=$(ollama run qwen2.5:3b \
 "Chào, bạn chạy local được không? Trả lời ngắn gọn.")

cat > ollama_test.md <<EOF

# Kiểm tra Ollama local

## Lệnh

\`\`\`bash
ollama run qwen2.5:3b "Chào, bạn chạy local được không?"
\`\`\`

## Kết quả

\`\`\`text
$OLLAMA_RESPONSE
\`\`\`

> Máy sử dụng RAM 8GB nên chọn qwen2.5:3b thay cho qwen2.5:7b.
> EOF
