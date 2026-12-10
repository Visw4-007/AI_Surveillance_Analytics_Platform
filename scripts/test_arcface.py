import os
import sys
import cv2
import numpy as np

# Ensure project root is in Python path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from core.embedding.arcface_embedder import ArcFaceEmbedder


def main():
    model_path = os.path.join(PROJECT_ROOT, "models", "embedding", "w600k_r50.onnx")

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")

    embedder = ArcFaceEmbedder(model_path, use_gpu=False)

    img_path = os.path.join(os.path.dirname(__file__), "test_face.png")

    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Test image not found at {img_path}")

    img = cv2.imread(img_path)

    if img is None:
        raise ValueError("Failed to read test image.")

    embedding = embedder.get_embedding(img)

    print("Embedding shape:", embedding.shape)
    print("L2 Norm:", np.linalg.norm(embedding))


if __name__ == "__main__":
    main()