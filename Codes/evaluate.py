"""Evaluate the deployed model:  python evaluate.py /path/to/test
The folder needs one subfolder per class (ALM, Blue_finger, ...)."""
import sys
import time
from pathlib import Path

import cv2
import numpy as np

from classifier import CLASSES, NailClassifier

root = Path(sys.argv[1])
model, cm, tops, ms = NailClassifier(), np.zeros((6, 6), int), [], []
for i, c in enumerate(CLASSES):
    if not (root / c).is_dir():
        sys.exit(f"Folder not found: {root / c}")
    for p in sorted((root / c).iterdir()):
        img = cv2.imread(str(p))
        if img is None:
            continue
        t = time.perf_counter()
        s = list(model.predict(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).values())
        ms.append((time.perf_counter() - t) * 1000)
        j = int(np.argmax(s))
        cm[i, j] += 1
        tops.append((s[j], i == j))
if not tops:
    sys.exit("No images found")
print("confusion matrix (rows = true, columns = predicted):", CLASSES, sep="\n")
print(cm)
for i, c in enumerate(CLASSES):
    print(f"{c:15s} recall {cm[i, i] / max(cm[i].sum(), 1):.3f}  precision {cm[i, i] / max(cm[:, i].sum(), 1):.3f}")
print(f"accuracy {np.trace(cm) / cm.sum():.4f}  ({cm.sum()} images), median {np.median(ms):.0f} ms/image")
print("\nMIN_SCORE  answered   correct when answered")
for th in (0, .5, .6, .7, .8, .9):
    k = [ok for s, ok in tops if s >= th]
    print(f"{th:8.2f}  {len(k) / len(tops):8.1%}  {np.mean(k) if k else 0:8.1%}")
