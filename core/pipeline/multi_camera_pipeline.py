from core.pipeline.vision_pipeline import VisionPipeline


class MultiCameraPipeline:
    """
    Shared vision pipeline for all cameras.
    """

    def __init__(self):
        self.pipeline = VisionPipeline()

    def process_frame(self, frame):
        return self.pipeline.process_frame(frame)