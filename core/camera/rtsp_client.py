import cv2


class RTSPCamera:

    def __init__(self, url):
        self.cap = cv2.VideoCapture(url)

    def read(self):
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        self.cap.release()