# Face Recognition Attendance Tracker

A Flask and OpenCV prototype for registering faces and recording attendance through a camera-based recognition workflow.

## Features

- Face registration for users.
- Face detection and recognition using OpenCV.
- Attendance marking through a live camera feed.
- Attendance summaries for registered users.
- Separate user-facing and admin-facing pages.

## Repository structure

The application is organised around a Flask entry point, face-recognition logic, HTML templates, static assets, registered face images, and attendance records. Refer to the actual repository tree for the current filenames and paths.

## Technology

- Python
- Flask
- OpenCV
- HTML and CSS
- CSV-based attendance storage

## Run locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the packages listed in `requirements.txt`.
4. Run the Flask application:

```bash
python app.py
```

5. Open the local address printed by Flask in a browser and grant camera permission when prompted.

Camera access and OpenCV behaviour depend on the local operating system, browser, and camera configuration.

## Privacy and security considerations

Facial images and attendance records are sensitive personal data. This prototype should only be tested with informed consent and controlled access. Before any real deployment, define retention and deletion policies, secure stored face images, add authentication and role-based authorisation, protect attendance records from tampering, and assess applicable privacy requirements. Do not expose the registered-face directory or attendance CSV publicly.

## Limitations

Recognition accuracy can vary with lighting, camera quality, face angle, and changes in appearance. A face match should not be treated as a fully reliable identity-verification mechanism without validation and a fallback attendance process.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
