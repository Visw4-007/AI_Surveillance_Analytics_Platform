from core.camera.usb_camera import USBCamera
from core.camera.rtsp_client import RTSPCamera
from core.camera.frame_queue import FrameQueue
from core.camera.camera_worker import CameraWorker


class CameraManager:

    def __init__(self):
        self.workers = []

    def add_usb_camera(self, source=0):
        camera = USBCamera(source)
        queue = FrameQueue()
        worker = CameraWorker(camera, queue)
        self.workers.append((worker, queue))
        return worker, queue

    def add_rtsp_camera(self, url):
        camera = RTSPCamera(url)
        queue = FrameQueue()
        worker = CameraWorker(camera, queue)
        self.workers.append((worker, queue))
        return worker, queue

    def start_all(self):
        for worker, _ in self.workers:
            worker.start()

    def stop_all(self):
        for worker, _ in self.workers:
            worker.stop()