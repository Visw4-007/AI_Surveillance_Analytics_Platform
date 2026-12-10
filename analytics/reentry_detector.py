import time


class ReEntryDetector:

    def __init__(self, cooldown_seconds=10):
        self.last_seen = {}
        self.cooldown = cooldown_seconds
        self.reentries = {}

    def update(self, detections):
        current_time = time.time()

        for obj in detections:
            identity = obj["identity"]

            if identity in self.last_seen:
                gap = current_time - self.last_seen[identity]
                if gap > self.cooldown:
                    self.reentries[identity] = self.reentries.get(identity, 0) + 1

            self.last_seen[identity] = current_time

        return self.reentries