from core.recognition.faiss_index import FaissIndex
from core.recognition.identity_manager import IdentityManager
from config.settings import settings


class Recognizer:

    def __init__(self):
        self.index = FaissIndex()
        self.identity_manager = IdentityManager()

    def recognize(self, embedding):
        identity = self.index.search(
            embedding,
            threshold=settings.SIMILARITY_THRESHOLD
        )

        if identity is None:
            identity = self.identity_manager.generate_identity()
            self.index.add(embedding, identity)

        return identity