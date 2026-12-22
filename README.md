# Face Recognition Attendance Tracker

A local Flask and OpenCV prototype that detects faces from a camera feed, compares detected face crops with locally registered images, and records attendance in a CSV file.

## Features

- Camera-based face detection using OpenCV Haar cascades.
- Basic face matching against locally stored grayscale face images.
- Attendance recording and per-person summaries in CSV format.
- Flask pages for the home, user, and admin views.

## Technology

Python, Flask, OpenCV, NumPy, Pandas, HTML, and CSS.

## Setup

Use Python 3.11 and a local virtual environment.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in a browser. The application requires a locally connected camera. Camera access is not provided by a remote hosting environment unless separately configured.

## Data files

- Registered face images are stored in `registered_faces/`.
- Attendance data is stored in `yearly_attendance.csv`.
- These local data files are excluded from Git by `.gitignore`. Back them up securely if needed.

## Important security and privacy limitations

**This is an educational prototype, not a production attendance or identity-verification system.**

- The current application does not implement user authentication or role-based access control. The admin and user routes must not be exposed to an untrusted network.
- The development server binds to localhost and debug mode is disabled. This is not a substitute for authentication, HTTPS, secure deployment, or a production WSGI server.
- Face matching uses a simple pixel-difference threshold, not a modern biometric recognition model. It can produce false matches and false rejections.
- There is no liveness detection or anti-spoofing protection.
- Face images and attendance records are sensitive personal data. Obtain informed consent, restrict access, define retention/deletion rules, and review applicable privacy requirements before any real use.
- Do not deploy this application publicly or use its output as the sole basis for payroll, disciplinary, or identity decisions.

## Validation

GitHub Actions installs the declared dependencies and compiles the Python files. This does not test camera hardware, face-match accuracy, attendance correctness under concurrent requests, or production security.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
