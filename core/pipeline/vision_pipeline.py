import cv2


class VisionPipeline:

    def __init__(self):
        from core.detection.detection_pipeline import DetectionPipeline
        from core.tracking.tracking_pipeline import TrackingPipeline
        from core.embedding.embedding_pipeline import EmbeddingPipeline
        from core.recognition.recognizer import Recognizer

        self.detection = DetectionPipeline()
        self.embedding = EmbeddingPipeline()
        self.tracking = TrackingPipeline()  # embedding-based
        self.recognition = Recognizer()

    def process_frame(self, frame):
        detections = self.detection.detect(frame)

        enriched_detections = []

        # 1️⃣ Extract embedding for each detection
        for det in detections:
            x1, y1, x2, y2 = det["bbox"]

            x1, y1 = max(0, int(x1)), max(0, int(y1))
            x2, y2 = min(frame.shape[1], int(x2)), min(frame.shape[0], int(y2))

            face = frame[y1:y2, x1:x2]

            if face.size == 0:
                continue

            embedding = self.embedding.get_embedding(face)

            enriched_detections.append({
                "bbox": det["bbox"],
                "embedding": embedding
            })

        # 2️⃣ Track using embeddings
        tracks = self.tracking.update(enriched_detections)

        results = []

        # 3️⃣ Recognize identity per tracked face
        for track in tracks:
            bbox = track["bbox"]
            track_id = track["track_id"]

            x1, y1, x2, y2 = bbox
            x1, y1 = max(0, int(x1)), max(0, int(y1))
            x2, y2 = min(frame.shape[1], int(x2)), min(frame.shape[0], int(y2))

            face = frame[y1:y2, x1:x2]

            if face.size == 0:
                continue

            embedding = self.embedding.get_embedding(face)
            label = self.recognition.recognize(embedding)

            results.append({
                "bbox": bbox,
                "track_id": track_id,
                "label": label,
            })

        return results