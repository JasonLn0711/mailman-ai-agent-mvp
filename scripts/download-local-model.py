#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from huggingface_hub import hf_hub_download

REPO_ID = "unsloth/gemma-4-26B-A4B-it-GGUF"
FILENAME = "gemma-4-26B-A4B-it-UD-IQ4_NL.gguf"
LOCAL_DIR = Path("models") / "gemma-4-26B-A4B-it-GGUF"


def main() -> None:
    LOCAL_DIR.mkdir(parents=True, exist_ok=True)
    path = hf_hub_download(
        repo_id=REPO_ID,
        filename=FILENAME,
        local_dir=str(LOCAL_DIR),
    )
    model_path = Path(path)
    size_gib = model_path.stat().st_size / 1024**3
    print(f"downloaded: {model_path}")
    print(f"size: {size_gib:.2f} GiB")


if __name__ == "__main__":
    main()
