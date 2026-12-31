"""Pi Camera via picamera2. Without a camera the app runs in upload-only mode."""
import threading


class PiCamera:
    def __init__(self):
        from picamera2 import Picamera2
        self.cam = Picamera2()
        # picamera2's "BGR888" gives a numpy array in R,G,B order, which the model needs.
        self.cam.configure(self.cam.create_video_configuration(
            main={"size": (1640, 1232), "format": "BGR888"}))
        if "AfMode" in self.cam.camera_controls:  # Camera Module 3
            self.cam.set_controls({"AfMode": 2, "AfRange": 1})  # continuous, macro
        self.cam.start()
        self.lock = threading.Lock()

    def square(self):
        """Centre square in RGB. The model gets exactly what the screen shows."""
        with self.lock:
            f = self.cam.capture_array("main")
        h, w = f.shape[:2]
        s = int(min(h, w) * 0.7)
        y, x = (h - s) // 2, (w - s) // 2
        return f[y:y + s, x:x + s].copy()


def open_camera():
    try:
        return PiCamera()
    except Exception as e:
        print(f"[camera] not found ({e}); running in upload-only mode")
        return None
