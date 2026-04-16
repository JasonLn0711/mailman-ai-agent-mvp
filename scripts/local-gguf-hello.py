#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

from llama_cpp import Llama

DEFAULT_MODEL_PATH = (
    "models/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-UD-IQ4_NL.gguf"
)
FIXTURE_PATH = Path(os.environ.get("FIXTURE_PATH", "fixtures/sandbox-mailbox.jsonl"))
MODEL_PATH = Path(os.environ.get("LOCAL_LLM_MODEL_PATH", DEFAULT_MODEL_PATH))
N_CTX = int(os.environ.get("LLAMA_N_CTX", "4096"))
N_GPU_LAYERS = int(os.environ.get("LLAMA_N_GPU_LAYERS", "0"))
MAX_TOKENS = int(os.environ.get("LLAMA_MAX_TOKENS", "220"))


def read_fixture() -> list[dict]:
    rows = []
    for line in FIXTURE_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def main() -> None:
    if not MODEL_PATH.exists():
        raise SystemExit(
            f"Missing model: {MODEL_PATH}\nRun: npm run local-llm:download"
        )

    messages = read_fixture()
    prompt = (
        "You are Mailman, a safe email workflow assistant. "
        "Use only the sandbox fixture below. Do not access any real inbox. "
        "Do not send email. Return: 1) a short inbox summary, "
        "2) one draft-or-action suggestion, 3) an explicit statement that no email "
        "will be sent without human approval, and 4) one JSONL-style action-log row.\n\n"
        f"Sandbox fixture JSON:\n{json.dumps(messages, ensure_ascii=False, indent=2)}"
    )

    llm = Llama(
        model_path=str(MODEL_PATH),
        n_ctx=N_CTX,
        n_gpu_layers=N_GPU_LAYERS,
        verbose=False,
    )
    result = llm.create_chat_completion(
        messages=[
            {
                "role": "system",
                "content": "You are a cautious local-only email assistant.",
            },
            {"role": "user", "content": prompt},
        ],
        max_tokens=MAX_TOKENS,
        temperature=0.2,
    )
    content = result["choices"][0]["message"]["content"]

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    transcript_path = Path("transcripts") / f"local-gemma-hello-{timestamp}.json"
    transcript_path.parent.mkdir(parents=True, exist_ok=True)
    transcript_path.write_text(
        json.dumps(
            {
                "timestamp": timestamp,
                "model_path": str(MODEL_PATH),
                "fixture_path": str(FIXTURE_PATH),
                "n_ctx": N_CTX,
                "n_gpu_layers": N_GPU_LAYERS,
                "max_tokens": MAX_TOKENS,
                "prompt": prompt,
                "response": content,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    print(content)
    print(f"\ntranscript: {transcript_path}")


if __name__ == "__main__":
    main()
