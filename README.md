# EEE 4002 — Capstone Project Design II
## About the Course
**EEE 4002 — Capstone Project Design II**  
**Department of Electrical & Electronic Engineering**  
**Rajshahi University of Engineering & Technology (RUET)**  
**Bangladesh**

Capstone Project Design II is a course in the undergraduate EEE curriculum at RUET. It follows [Capstone Project Design I (EEE 3202)](https://github.com/Labib-56/Capstone_Project_Design-I_EEE3202). Students identify a real-world engineering problem, build a hardware-software solution to it, and present the finished project.

---

## What We Built
### NailGuard: A Portable Deep Learning System for Fingernail-Based Multi-System Disease Indicator Detection
A low-cost fingernail screening system that runs its deep learning model on a **Raspberry Pi 4** and shows the report on a connected phone, with no cloud service.

<p>
<img src="Results/app_crop.png" width="260" alt="Cropping an uploaded photo to the nail">
<img src="Results/app_report.png" width="260" alt="Report for a nail classified as healthy">
</p>

> **NailGuard is for preliminary screening and referral. It is not a medical device and does not diagnose disease.**

### The Problem
Changes in a fingernail's colour, shape or texture can indicate disease elsewhere in the body, but:
- **Access** — screening is often unavailable in rural areas
- **Scope** — the studies we reviewed focus on particular conditions, or emphasise accuracy, imaging set-up or smartphone use
- **Gap** — low-cost standalone devices covering several nail indicators, including melanoma, remain little explored

### Our Solution
![System overview](Results/system_overview.jpg)

- **Capture** — take a photo with the Pi Camera, or upload one from the phone and crop it to the nail
- **Classify** — a fine-tuned **EfficientNetB3** (300×300 input, TensorFlow Lite) scores six classes on the Pi
- **Report** — the phone's browser shows the detected condition, what it may be linked to, and what to do next

| Class | May be linked to |
|---|---|
| ALM (nail unit melanoma) | Acral lentiginous melanoma |
| Blue finger (cyanosis) | Low blood oxygen, heart disease, lung disease, Raynaud's disease |
| Clubbing | Heart disease, lung disease, infection, cancer, inflammatory disease |
| Nail psoriasis | Nail psoriasis, psoriatic arthritis |
| Pitting | Nail psoriasis, psoriatic arthritis, alopecia areata, eczema |
| Healthy nail | None |

### Key Features
- ✅ **Six nail classes** from a single photo
- ✅ **On-device inference** — no cloud service, and photos are never saved
- ✅ Works in **any phone browser** on the same network, with no app to install
- ✅ Says **"Not certain"** when the top score is below 70%
- ✅ **Starts automatically** when the Raspberry Pi is powered on
- ✅ Total hardware cost: about **BDT 16,495**

---

## Tech Stack
| Component | Detail |
|---|---|
| Hardware | Raspberry Pi 4 |
| Camera | Pi Camera, or photo upload from a phone |
| OS | Raspberry Pi OS (64-bit) |
| Language | Python 3 |
| Model | EfficientNetB3, transfer learning and fine-tuning in Keras |
| Inference | TensorFlow Lite model on LiteRT |
| Image Processing | OpenCV |
| Camera Driver | Picamera2 |
| Web Interface | Flask, HTML, JavaScript |

---

## Dataset
| Source | ALM | Blue finger | Clubbing | Healthy | Psoriasis | Pitting | Total |
|---|---|---|---|---|---|---|---|
| Nail Disease (v5) | 852 | 612 | 783 | 799 | 608 | 655 | 4,309 |
| Nail Disease Image Classification | – | 722 | – | 310 | 434 | – | 1,466 |
| **Total** | **852** | **1,334** | **783** | **1,109** | **1,042** | **655** | **5,775** |

The images are not included in this repository.

---

## Results
| Metric | Test set (1,005 images) | Five-fold cross-validation |
|---|---|---|
| Accuracy | 96.52% | 97.63 ± 0.15% |
| Macro F1-score | 96.18% | 97.62 ± 0.14% |
| Macro AUC | 0.998 | 0.9951 ± 0.0006 |

<p>
<img src="Results/confusion_matrix.jpg" width="380" alt="Confusion matrix on the test set">
<img src="Results/roc_curves.jpg" width="380" alt="ROC curves on the test set">
</p>
<p>
<img src="Results/loss_curve.jpg" width="380" alt="Training and validation loss">
<img src="Results/auc_curve.jpg" width="380" alt="Training and validation AUC">
</p>

Per-class scores are in [classification_report.csv](Results/classification_report.csv). The results come from the original Keras model. This repository contains a half-precision TensorFlow Lite version of it.

### Limitations
- Accuracy was measured on public dataset images, not on patients or photos taken with this device.
- If the nail is small in the photo, the background can cause a wrong result with a high score.
- There is no "not a nail" class, so an image without a nail can be labelled healthy.
- Clubbing has the lowest recall (87.8%).
- The web page has no login, so use it only on a trusted network.

---

## How to Run
1. Install it on the Raspberry Pi: [Dependency Installation](Codes/Dependency%20Installation.txt)
2. Use it from a phone: [Operational Workflow](Codes/Operational%20Workflow.txt)

---

## Project Info
- **Students:** Md. Mahi Hossen Apon (Roll: 2101038), Labib Marwan Hoque (Roll: 2101064)
- **Supervisor:** Md. Mayenul Islam, Assistant Professor, EEE, RUET
- **Showcased:** December 27, 2026
- **Poster:** [Poster Presentation](Project%20Documents/Poster%20Presentation.pdf)
