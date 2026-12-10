import faiss
import numpy as np


class FaissIndex:

    def __init__(self, dim=512):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.id_map = []

    def add(self, embedding, identity):
        embedding = np.array([embedding]).astype("float32")
        self.index.add(embedding)
        self.id_map.append(identity)

    def search(self, embedding, threshold=0.5):
        if self.index.ntotal == 0:
            return None

        embedding = np.array([embedding]).astype("float32")
        distances, indices = self.index.search(embedding, 1)

        distance = distances[0][0]
        idx = indices[0][0]

        if distance < threshold:
            return self.id_map[idx]

        return None