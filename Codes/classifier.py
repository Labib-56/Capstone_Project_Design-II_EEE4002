"""NailGuard model: RGB uint8 image -> score for each of the six classes."""
import threading
from pathlib import Path

import cv2
import numpy as np

try:
    from ai_edge_litert.interpreter import Interpreter
except ImportError:  # fall back to full TensorFlow
    from tensorflow.lite import Interpreter

# Same order as the training labels (alphabetical).
CLASSES = ["ALM", "Blue_finger", "Clubbing", "Healthy_Nail", "Nail_Psoriasis", "Pitting"]
MODEL = Path(__file__).parent / "model" / "nailguard_float16.tflite"
SIZE = 300


class NailClassifier:
    def __init__(self, path=MODEL, threads=4):
        self.net = Interpreter(model_path=str(path), num_threads=threads)
        self.net.allocate_tensors()
        self.inp = self.net.get_input_details()[0]["index"]
        self.out = self.net.get_output_details()[0]["index"]
        self.lock = threading.Lock()

    def predict(self, rgb):
        # Feed raw 0-255 values: rescaling and normalization are inside the model.
        x = cv2.resize(rgb, (SIZE, SIZE), interpolation=cv2.INTER_LINEAR)
        x = x.astype(np.float32)[None]
        with self.lock:
            self.net.set_tensor(self.inp, x)
            self.net.invoke()
            p = self.net.get_tensor(self.out)[0]
        return {c: float(v) for c, v in zip(CLASSES, p)}
