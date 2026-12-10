from core.camera.camera_worker import CameraWorker
from core.pipeline.multi_camera_pipeline import MultiCameraPipeline


class CameraService:
    """
    Manages multiple camera workers.
    """

    def __init__(self):
        self.cameras = {}
        self.pipeline = MultiCameraPipeline()

    def add_camera(self, camera_id, source):
        if camera_id in self.cameras:
            print(f"[WARN] Camera {camera_id} already exists")
            return

        print(f"[INFO] Creating worker for {camera_id}")

        worker = CameraWorker(
            camera_id=camera_id,
            source=source,
            pipeline=self.pipeline,
       )

        worker.start()

        print(f"[INFO] Worker thread started for {camera_id}")

        self.cameras[camera_id] = worker

    def list_cameras(self):
        return [
            {
                "camera_id": cam_id,
                "status": "running" if worker.running else "stopped",
            }
            for cam_id, worker in self.cameras.items()
        ]

    def stop_all(self):
        for worker in self.cameras.values():
            worker.stop()