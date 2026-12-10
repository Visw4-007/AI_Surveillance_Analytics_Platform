# scripts/download_models.py

import requests
from pathlib import Path
from config.settings import BASE_DIR


DETECTION_URL = "https://github.com/derronqi/yolov8-face/releases/download/v1.0/yolov8n-face.pt"
EMBEDDING_URL = "https://github.com/deepinsight/insightface/releases/download/v0.7/w600k_r50.onnx"

DETECTION_PATH = BASE_DIR / "models" / "detection" / "yolov8n-face.pt"
EMBEDDING_PATH = BASE_DIR / "models" / "embedding" / "w600k_r50.onnx"


def download_file(url, path):
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        print(f"[SKIP] Already exists: {path}")
        return

    print(f"[DOWNLOADING] {url}")
    r = requests.get(url, stream=True)

    with open(path, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)

    print(f"[DONE] Saved to {path}")


def main():
    download_file(DETECTION_URL, DETECTION_PATH)
    download_file(EMBEDDING_URL, EMBEDDING_PATH)
    print("All models ready.")


if __name__ == "__main__":
    main()