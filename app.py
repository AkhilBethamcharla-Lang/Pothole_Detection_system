from flask import Flask, render_template, request
from ultralytics import YOLO
from werkzeug.utils import secure_filename
import os
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Folders
UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"
DATABASE_FOLDER = "database"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)
os.makedirs(DATABASE_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["RESULT_FOLDER"] = RESULT_FOLDER

# Database
DATABASE = os.path.join(DATABASE_FOLDER, "potholes.db")


def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_name TEXT,
            potholes INTEGER,
            confidence REAL,
            date_time TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()

# Load trained model
print("Loading model...")
model = YOLO("best.pt")
print("Model loaded successfully!")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():

    print("\n========== DETECTION STARTED ==========")

    if "image" not in request.files:
        print("ERROR: No image field")
        return "No image uploaded"

    image = request.files["image"]

    if image.filename == "":
        print("ERROR: No filename")
        return "No image selected"

    filename = secure_filename(image.filename)

    print("Image:", filename)

    # Save uploaded image
    upload_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    image.save(upload_path)

    print("Uploaded image saved:", upload_path)

    # Run YOLO
    print("Running YOLO...")

    results = model.predict(
        source=upload_path,
        conf=0.25,
        save=False,
        verbose=False
    )

    print("YOLO completed")

    # Count detections
    pothole_count = len(results[0].boxes)

    print("Potholes detected:", pothole_count)

    # Confidence
    if pothole_count > 0:

        confidence_values = (
            results[0].boxes.conf.cpu().tolist()
        )

        average_confidence = round(
            sum(confidence_values)
            / len(confidence_values)
            * 100,
            2
        )

    else:

        average_confidence = 0

    print(
        "Average confidence:",
        average_confidence
    )

    # Save image with bounding boxes
    result_path = os.path.join(
        RESULT_FOLDER,
        filename
    )

    results[0].save(
        filename=result_path
    )

    print("Result saved:", result_path)

    # Save database record
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections
        (image_name, potholes, confidence, date_time)
        VALUES (?, ?, ?, ?)
    """, (
        filename,
        pothole_count,
        average_confidence,
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    conn.commit()
    conn.close()

    print("Database updated")
    print("========== DETECTION FINISHED ==========\n")

    return render_template(
        "result.html",
        image_path=filename,
        potholes=pothole_count,
        confidence=average_confidence
    )


@app.route("/history")
def history():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            image_name,
            potholes,
            confidence,
            date_time
        FROM detections
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )


if __name__ == "__main__":
    app.run(debug=True)