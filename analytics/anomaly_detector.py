class AnomalyDetector:

    def __init__(self, max_allowed_people=10):
        self.max_allowed_people = max_allowed_people

    def check(self, detections):
        count = len(detections)

        if count > self.max_allowed_people:
            return {
                "type": "crowd_overflow",
                "count": count
            }

        return None