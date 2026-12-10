import time


class VisitorCounter:

    def __init__(self):
        self.unique_visitors = set()
        self.total_entries = 0
        self.last_seen = {}

    def update(self, detections):
        current_time = time.time()

        for obj in detections:
            identity = obj["identity"]

            if identity not in self.unique_visitors:
                self.unique_visitors.add(identity)
                self.total_entries += 1

            self.last_seen[identity] = current_time

        return {
            "unique_count": len(self.unique_visitors),
            "total_entries": self.total_entries
        }