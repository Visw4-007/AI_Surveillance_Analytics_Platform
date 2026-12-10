# services/recognition_service.py

from core.pipeline.vision_pipeline import VisionPipeline


class RecognitionService:
    """
    Orchestrates detection → tracking → embedding → recognition.
    """

    def __init__(self):
        self.pipeline = VisionPipeline()

    def process_frame(self, frame):
        """
        Process a single frame through the vision pipeline.
        """
        return self.pipeline.process(frame)