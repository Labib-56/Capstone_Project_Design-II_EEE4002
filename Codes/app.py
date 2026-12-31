"""NailGuard web app: runs on the Raspberry Pi, opens in any browser on the same network."""
import base64
import time

import cv2
import numpy as np
from flask import Flask, Response, jsonify, render_template, request

from camera import open_camera
from classifier import NailClassifier
from report import build_report

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024
model = NailClassifier()
camera = open_camera()


def jpeg(rgb, size):
    small = cv2.resize(rgb, (size, size), interpolation=cv2.INTER_AREA)
    return cv2.imencode(".jpg", cv2.cvtColor(small, cv2.COLOR_RGB2BGR))[1].tobytes()


def analyse(rgb):
    t = time.perf_counter()
    r = build_report(model.predict(rgb), rgb)
    r["ms"] = round((time.perf_counter() - t) * 1000)
    r["image"] = "data:image/jpeg;base64," + base64.b64encode(jpeg(rgb, 480)).decode()
    return jsonify(r)  # photos and reports are never saved


@app.get("/")
def index():
    return render_template("index.html", camera=camera is not None)


@app.get("/frame.jpg")
def frame():
    if camera is None:
        return "", 404
    return Response(jpeg(camera.square(), 480), mimetype="image/jpeg",
                    headers={"Cache-Control": "no-store"})


@app.post("/capture")
def capture():
    if camera is None:
        return jsonify(error="Camera not found."), 503
    return analyse(camera.square())


@app.post("/upload")
def upload():
    f = request.files.get("photo")
    img = cv2.imdecode(np.frombuffer(f.read(), np.uint8), cv2.IMREAD_COLOR) if f else None
    if img is None:
        return jsonify(error="Could not open that photo. Use a JPG or PNG."), 400
    return analyse(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, threaded=True)
