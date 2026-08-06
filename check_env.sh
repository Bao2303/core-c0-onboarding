#!/usr/bin/env bash

echo "=== C0 ENVIRONMENT ==="

echo
uv --version
python --version
node --version
npm --version
git --version
docker --version
ffmpeg -version | head -n 1
ollama --version

echo
echo "=== OLLAMA MODELS ==="
ollama list
