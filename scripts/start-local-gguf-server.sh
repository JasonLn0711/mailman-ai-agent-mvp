#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

model_path="${LOCAL_LLM_MODEL_PATH:-models/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-UD-IQ4_NL.gguf}"
host="${LOCAL_LLM_HOST:-127.0.0.1}"
port="${LOCAL_LLM_PORT:-8001}"
n_ctx="${LLAMA_N_CTX:-2048}"
n_gpu_layers="${LLAMA_N_GPU_LAYERS:-0}"
model_alias="${LOCAL_LLM_MODEL_ALIAS:-local-gemma-mailman}"

if [[ ! -f "$model_path" ]]; then
  echo "Missing model: $model_path" >&2
  echo "Run: npm run local-llm:download" >&2
  exit 1
fi

if [[ ! -d .venv ]]; then
  echo "Missing .venv. Run: npm run local-llm:venv" >&2
  exit 1
fi

. .venv/bin/activate

python -m llama_cpp.server \
  --model "$model_path" \
  --model_alias "$model_alias" \
  --host "$host" \
  --port "$port" \
  --n_ctx "$n_ctx" \
  --n_gpu_layers "$n_gpu_layers"
