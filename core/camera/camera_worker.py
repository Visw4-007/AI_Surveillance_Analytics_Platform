import threading
import cv2
import time


class CameraWorker(threading.Thread):
    """
    Handles single camera lifecycle and vision processing loop.
    """

    def __init__(self, camera_id, source, pipeline):
        super().__init__()
        self.camera_id = camera_id
        self.source = source
        self.pipeline = pipeline
        self.running = False
        self.cap = None

    def run(self):
        self.cap = cv2.VideoCapture(self.source)

        if not self.cap.isOpened():
            print(f"[ERROR] Cannot open camera {self.source}")
            return

        print(f"[INFO] Camera {self.camera_id} started")

        self.running = True

        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                break

            # Run vision pipeline
            results = self.pipeline.process_frame(frame)

            # Draw results
            for obj in results:
                x1, y1, x2, y2 = map(int, obj["bbox"])
                track_id = obj.get("track_id", -1)
                label = obj.get("label", "Unknown")

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"ID:{track_id} {label}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

            cv2.imshow(f"Camera {self.camera_id}", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        self.stop()

    def stop(self):
        self.running = False

        if self.cap:
            self.cap.release()

        cv2.destroyAllWindows()
        print(f"[INFO] Camera {self.camera_id} stopped")