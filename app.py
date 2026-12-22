from datetime import datetime
import os
import re

import cv2
import numpy as np
from flask import Flask, Response, jsonify, render_template, request
from werkzeug.utils import secure_filename

from face_recognition import (
    add_name_to_attendance,
    calculate_attendance_stats,
    initialize_yearly_attendance,
    mark_attendance,
    recognize_face,
    registered_faces_dir,
)

app = Flask(__name__)
initialize_yearly_attendance()

CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
if face_cascade.empty():
    raise RuntimeError("OpenCV face-detection cascade could not be loaded.")

video_capture = None
output_frame = None


def get_camera():
    """Open the local webcam on demand."""
    global video_capture
    if video_capture is None or not video_capture.isOpened():
        video_capture = cv2.VideoCapture(0)
    return video_capture


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/user")
def user_page():
    return render_template("user.html")


@app.route("/admin")
def admin_page():
    return render_template("admin.html")


@app.route("/video_feed")
def video_feed():
    """Stream webcam frames; this route is intended for local demonstration only."""
    def generate_frames():
        global output_frame
        camera = get_camera()
        if not camera.isOpened():
            return
        while True:
            success, frame = camera.read()
            if not success or frame is None:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100)
            )
            for (x, y, width, height) in faces:
                face_roi = gray[y:y + height, x:x + width]
                label = recognize_face(face_roi)
                cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
                cv2.putText(
                    frame, label, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2
                )

            output_frame = frame.copy()
            encoded, buffer = cv2.imencode(".jpg", frame)
            if not encoded:
                continue
            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n" + buffer.tobytes() + b"\r\n"
            )

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/register", methods=["POST"])
def register():
    """Register a detected face for this local prototype."""
    raw_name = (request.form.get("name") or "").strip()
    safe_name = secure_filename(raw_name)
    if not safe_name or len(safe_name) > 50 or not re.fullmatch(r"[A-Za-z0-9_-]+", safe_name):
        return jsonify(message="Enter a name using letters, numbers, underscores, or hyphens (max 50 characters)."), 400

    camera = get_camera()
    if not camera.isOpened():
        return jsonify(message="Camera is unavailable. Check connection and permissions."), 503
    success, frame = camera.read()
    if not success or frame is None:
        return jsonify(message="Could not read a frame from the camera. Try again."), 503

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100)
    )
    if len(faces) == 0:
        return jsonify(message="No face detected. Try again."), 422

    x, y, width, height = faces[0]
    face_crop = gray[y:y + height, x:x + width]
    file_path = os.path.join(registered_faces_dir, f"{safe_name}.jpg")
    if not cv2.imwrite(file_path, face_crop):
        return jsonify(message="Could not save the face image."), 500

    return jsonify(message=add_name_to_attendance(safe_name))


@app.route("/mark_attendance_route", methods=["POST"])
def mark_attendance_route():
    """Mark attendance for faces detected in the latest streamed frame."""
    global output_frame
    if output_frame is None:
        return jsonify(message="No camera frame is available. Start the video feed first."), 503

    gray = cv2.cvtColor(output_frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100)
    )
    today = datetime.now().strftime("%Y-%m-%d")
    recognized = []
    for (x, y, width, height) in faces:
        label = recognize_face(gray[y:y + height, x:x + width])
        if label != "Unknown":
            recognized.append(label)

    if not recognized:
        return jsonify(message="No registered face was recognised."), 404

    messages = [mark_attendance(person, today) for person in sorted(set(recognized))]
    return jsonify(message=" ".join(messages))


@app.route("/calculate_attendance", methods=["POST"])
def calculate_attendance():
    name = (request.form.get("name") or "").strip()
    if not name or len(name) > 50:
        return jsonify(message="Provide a valid registered name."), 400
    summary = calculate_attendance_stats(name)
    return jsonify(message=summary or "No attendance data is available.")


if __name__ == "__main__":
    # Local-only educational demo. Do not expose the Flask development server.
    app.run(host="127.0.0.1", port=5000, debug=False)
