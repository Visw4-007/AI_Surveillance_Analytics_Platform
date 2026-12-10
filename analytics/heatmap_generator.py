import numpy as np


class HeatmapGenerator:

    def __init__(self, width=1280, height=720):
        self.heatmap = np.zeros((height, width), dtype=np.float32)

    def update(self, detections):
        for obj in detections:
            x1, y1, x2, y2 = obj["bbox"]
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            if 0 <= cy < self.heatmap.shape[0] and 0 <= cx < self.heatmap.shape[1]:
                self.heatmap[cy, cx] += 1

        return self.heatmap