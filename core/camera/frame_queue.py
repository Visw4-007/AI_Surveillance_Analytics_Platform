from queue import Queue


class FrameQueue:

    def __init__(self, maxsize=10):
        self.queue = Queue(maxsize=maxsize)

    def put(self, frame):
        if not self.queue.full():
            self.queue.put(frame)

    def get(self):
        if not self.queue.empty():
            return self.queue.get()
        return None