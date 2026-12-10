from core.detection.yolo_face_detector import YOLOFaceDetector


class DetectionPipeline:
    """
    Detection abstraction layer.
    """

    def __init__(self):
        self.detector = YOLOFaceDetector()

    def detect(self, frame):
        """
        Returns standardized detection format.
        """
        return self.detector.detect(frame)