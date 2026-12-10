import numpy as np
import onnxruntime as ort
import cv2
import torch


class ArcFaceEmbedder:
    """
    Production ArcFace ONNX embedder with GPU support.
    """

    def __init__(self, model_path: str):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        providers = (
            ["CUDAExecutionProvider", "CPUExecutionProvider"]
            if self.device == "cuda"
            else ["CPUExecutionProvider"]
        )

        self.session = ort.InferenceSession(
            model_path,
            providers=providers
        )

        self.input_name = self.session.get_inputs()[0].name

        print(f"[ArcFace] Model loaded | GPU: {self.device == 'cuda'}")

        # warmup
        dummy = np.zeros((1, 3, 112, 112), dtype=np.float32)
        self.session.run(None, {self.input_name: dummy})
        print("[ArcFace] Warmup complete")

    def preprocess(self, face):
        face = cv2.resize(face, (112, 112))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
        face = face.astype(np.float32) / 255.0
        face = (face - 0.5) / 0.5
        face = np.transpose(face, (2, 0, 1))
        face = np.expand_dims(face, axis=0)
        return face

    def get_embedding(self, face):
        if face is None or face.size == 0:
            return None

        input_tensor = self.preprocess(face)

        embedding = self.session.run(
            None,
            {self.input_name: input_tensor}
        )[0]

        embedding = embedding.flatten()

        # L2 normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm

        return embedding