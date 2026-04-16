#!/usr/bin/env python3
from __future__ import annotations

import urllib.request

REPO_ID = "unsloth/gemma-4-26B-A4B-it-GGUF"
FILENAME = "gemma-4-26B-A4B-it-UD-IQ4_NL.gguf"
URL = f"https://huggingface.co/{REPO_ID}/resolve/main/{FILENAME}"


def main() -> None:
    request = urllib.request.Request(URL, method="HEAD")
    with urllib.request.urlopen(request, timeout=30) as response:
        size = int(response.headers.get("content-length", "0"))
        size_gib = size / 1024**3
        etag = response.headers.get("etag", "").strip('"')

    print(f"repo: {REPO_ID}")
    print(f"file: {FILENAME}")
    print(f"size: {size_gib:.2f} GiB ({size} bytes)")
    print(f"etag: {etag}")


if __name__ == "__main__":
    main()
