# 🚧 AI-Based PathHole Detection System

An AI-powered road safety application that detects potholes in road images and videos using computer vision and deep learning.

The system uses YOLO object detection to identify potholes and provides a web interface built with Flask.

## 📌 Project Overview

Road potholes are a major cause of accidents and vehicle damage. This project aims to automate pothole detection using artificial intelligence, helping identify damaged road surfaces more efficiently.

Users can upload road images or videos to detect potholes through a simple web application.

## 🎯 Objectives

* Detect potholes automatically using deep learning.
* Improve road safety through computer vision.
* Provide a user-friendly web interface.
* Display detection results with bounding boxes.
* Support road damage identification from images and videos.

## 🛠️ Technologies Used

| Technology | Purpose                    |
| ---------- | -------------------------- |
| Python     | Core programming language  |
| Flask      | Web application framework  |
| YOLO       | Object detection           |
| OpenCV     | Image and video processing |
| HTML       | Web page structure         |
| CSS        | User interface styling     |
| PyTorch    | Deep learning framework    |

## 📂 Project Structure

```text
PathHole_Detection_System/
│
├── app.py
├── best.pt
├── yolo11n.pt
├── requirements.txt
├── .gitignore
│
├── database/
├── dataset/
├── model/
|   └──pathole_model.py
├── runs/
│   └── detect/
├── screenshots/
├── static/
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AkhilBethamcharla-Lang/Pothole_Detection_system.git
```

### 2. Navigate to the project directory

```bash
cd Pothole_Detection_system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🧠 Model Information

The project uses a trained YOLO model (`best.pt`) for pothole detection.

The model processes input images or videos and identifies potholes by drawing bounding boxes around detected objects.

## 📸 Screenshots

Screenshots of the application are available in the `screenshots/` folder.

<!-- Add screenshots here after uploading them to GitHub. -->

## 🚀 Future Enhancements

* Real-time pothole detection using live camera feeds.
* GPS-based pothole location tracking.
* Integration with road maintenance systems.
* Mobile application support.
* Improved detection accuracy using larger datasets.

## 👨‍💻 Developer

**Akhil Bethamcharla**

B.Tech – Computer Science and Engineering (AI & ML)

## 📜 License

This project is developed for educational and academic purposes.
