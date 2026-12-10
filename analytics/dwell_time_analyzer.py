import time


class DwellTimeAnalyzer:

    def __init__(self):
        self.entry_times = {}
        self.total_dwell_time = {}

    def update(self, detections):
        current_time = time.time()

        active_identities = set()

        for obj in detections:
            identity = obj["identity"]
            active_identities.add(identity)

            if identity not in self.entry_times:
                self.entry_times[identity] = current_time

        for identity in list(self.entry_times.keys()):
            if identity not in active_identities:
                dwell = current_time - self.entry_times[identity]
                self.total_dwell_time[identity] = dwell
                del self.entry_times[identity]

        return self.total_dwell_time