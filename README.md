# Face Recognition Attendance Tracker

A Flask and OpenCV prototype that captures webcam frames, detects faces with a Haar cascade, compares detected face crops against locally registered images, and records attendance in a CSV file.

## Features
- Webcam frame streaming through Flask.
- Face detection with OpenCV's Haar cascade.
- Basic image-difference matching against locally stored face crops.
- CSV-based daily attendance records and attendance summaries.

## Local setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` on the same computer that has the webcam connected.

## Important limitations and privacy

**This is an educational local prototype, not a production attendance or biometric identity system.**

- The image-difference threshold is heuristic and has not been evaluated for false-acceptance or false-rejection rates.
- Haar cascade detection and pixel-difference matching are not robust biometric recognition methods; lighting, pose, camera quality, and similar-looking faces can cause errors.
- Face images and attendance records are stored locally. Obtain informed consent, restrict access, define retention/deletion rules, and protect backups before collecting any real person's data.
- Authentication, role-based authorization, CSRF protection, audit logging, encryption at rest, and a secure database are not implemented. Do not expose this app to the public internet or use it for real attendance until those controls are implemented and independently tested.
- The Flask development server is for local testing only. Debug mode is disabled by default, but this does not make the development server production-ready.
- Webcam access, live-stream behavior, and matching accuracy have not been tested in a clean deployment environment.

## Technology
Python, Flask, OpenCV, NumPy, and Pandas.

## Author
Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
