from ultralytics import YOLO
from config.settings import settings
import torch
import os


class YOLOFaceDetector:
    """
    Production YOLOv8 detector (GPU enabled).
    """

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        print(f"[YOLO] Loading official model on {self.device}...")
        print(f"[YOLO] Model Path: {settings.DETECTION_MODEL_PATH}")

        if os.path.exists(settings.DETECTION_MODEL_PATH):
            print(f"[YOLO] File Size: {os.path.getsize(settings.DETECTION_MODEL_PATH)} bytes")
        else:
            print("[YOLO] ERROR: Model file does not exist!")

        self.model = YOLO(settings.DETECTION_MODEL_PATH)
        self.model.to(self.device)

        self.conf = settings.DETECTION_CONFIDENCE
        self.iou = settings.DETECTION_IOU

    def detect(self, frame):
        results = self.model(
            frame,
            conf=self.conf,
            iou=self.iou,
            verbose=False
        )

        detections = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                conf = float(box.conf[0].cpu().numpy())

                detections.append({
                    "bbox": [float(x1), float(y1), float(x2), float(y2)],
                    "confidence": conf
                })

        return detections