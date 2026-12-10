from config.settings import settings
from core.embedding.arcface_embedder import ArcFaceEmbedder


class EmbeddingPipeline:

    def __init__(self):
        self.embedder = ArcFaceEmbedder(
            model_path=settings.EMBEDDING_MODEL_PATH
        )

    def get_embedding(self, face):
        if face is None or face.size == 0:
            return None

        return self.embedder.get_embedding(face)