# 👁️ VisionX
### AI-Powered Hand Gesture Recognition & Intelligent Human-Computer Interaction

<p align="center">
  <strong>Making human-computer interaction smarter, simpler, and touch-free.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv" />
  <img src="https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange" />
  <img src="https://img.shields.io/badge/Status-Under%20Development-purple" />
</p>

<p align="center">
  <a href="https://github.com/rizwana-28/AI--Gesture-Project">GitHub Repository</a>
</p>

---

## 🚀 About the Project

**VisionX** is a Python-based computer vision project designed to recognize human hand gestures in real time using a webcam.

The system uses **OpenCV** for video processing and **MediaPipe** for hand landmark detection. It identifies hand movements by analyzing landmark positions and classifying different gestures.

The broader vision is to develop an intelligent, touch-free interaction system that combines gesture recognition, facial expression analysis, and Augmented Reality (AR).

## 🎯 Project Objectives

- Develop real-time hand tracking using computer vision.
- Detect and analyze 21 hand landmarks.
- Recognize multiple human hand gestures.
- Explore intelligent human-computer interaction.
- Extend gesture recognition into practical applications.
- Explore facial expression recognition and AR integration.

## ✨ Key Features

### ✅ Implemented Features

| Feature | Description |
|---|---|
| Real-Time Hand Detection | Detects hands through a webcam |
| 21 Hand Landmarks | Tracks important hand points using MediaPipe |
| Open Palm Recognition | Identifies an open palm |
| Fist Recognition | Identifies a closed fist |
| Victory Recognition | Detects the two-finger victory gesture |
| One Finger Recognition | Detects an extended index finger |
| Thumbs Up Recognition | Identifies thumbs-up gestures |
| Gesture Stability | Uses recent predictions to reduce flickering |
| Multiple Hand Support | Supports detection of up to two hands |

### 🔮 Upcoming Features

| Feature | Planned Functionality |
|---|---|
| Advanced Gesture Recognition | Improve classification accuracy |
| Gesture-Based Computer Controls | Control computer actions using hand gestures |
| Facial Emotion Detection | Recognize facial expressions |
| AR Interface | Display virtual objects and interactive effects |
| Streamlit Web Application | Provide a browser-based interface |
| Live Deployment | Make the application accessible online |

## 🛠️ Technology Stack

| Technology | Usage |
|---|---|
| Python | Main programming language |
| OpenCV | Real-time video capture and image processing |
| MediaPipe | Hand detection and landmark tracking |
| NumPy | Numerical operations |
| Streamlit | Planned web application interface |

## 🧠 System Architecture

```text
              WEBCAM INPUT
                   |
                   v
          VIDEO FRAME CAPTURE
                   |
                   v
             OPENCV
          Image Processing
                   |
                   v
             MEDIAPIPE
          Hand Detection
                   |
                   v
          21 HAND LANDMARKS
                   |
                   v
          GESTURE ANALYSIS
                   |
                   v
        RULE-BASED CLASSIFICATION
                   |
                   v
          GESTURE RECOGNITION
                   |
                   v
          DISPLAY THE RESULT
```

## ⚙️ How It Works

1. **Video Acquisition:** OpenCV captures live video from the webcam.
2. **Preprocessing:** Video frames are converted from BGR to RGB.
3. **Hand Detection:** MediaPipe identifies the hand in each frame.
4. **Landmark Extraction:** The system detects 21 hand landmarks.
5. **Gesture Analysis:** Finger positions and landmark distances are evaluated.
6. **Gesture Classification:** Rule-based logic identifies the hand gesture.
7. **Result Visualization:** The recognized gesture is displayed on the webcam window.

## 👋 Supported Hand Gestures

| Gesture | Output |
|---|---|
| Open Palm | OPEN PALM |
| Closed Fist | FIST |
| Two Fingers | VICTORY |
| One Finger | ONE FINGER |
| Thumbs Up | THUMBS UP |
| Thumbs Down | THUMBS DOWN |
| Three Fingers | THREE FINGERS |
| Four Fingers | FOUR FINGERS |
| OK Sign | OK SIGN |

*Additional gestures are being tested and may require tuning for different hand orientations and camera conditions.*

## 📸 Project Screenshots

### 1. Real-Time Hand Tracking

![Hand Tracking](screenshots/hand_tracking.png)

### 2. Open Palm Recognition

![Open Palm](screenshots/open_palm.png)

### 3. Victory Gesture Recognition

![Victory Gesture](screenshots/victory.png)

### 4. Fist Recognition

![Fist](screenshots/fist.png)

### 5. Thumbs Up Recognition

![Thumbs Up](screenshots/thumbs_up.png)

*Replace these image paths with your actual screenshots. Remove any screenshot section for which you do not yet have an image.*

## 📂 Project Structure

```text
AI--Gesture-Project/
│
├── gesture_recognition.py
├── gesture_led.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── hand_tracking.png
    ├── open_palm.png
    ├── victory.png
    ├── fist.png
    └── thumbs_up.png
```

## 💻 Installation & Setup

### Prerequisites

- Python 3.11
- Webcam
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/rizwana-28/AI--Gesture-Project.git
```

### Step 2: Navigate to the Project

```bash
cd AI--Gesture-Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python gesture_recognition.py
```

Press **Q** to close the webcam window.

## 📦 Requirements

```text
mediapipe==0.10.21
opencv-python==4.11.0.86
numpy<2
```

## 📈 Future Enhancements

VisionX is planned to evolve into a more advanced intelligent interaction platform through:

- Machine learning-based gesture classification.
- Better recognition across different hand orientations.
- Gesture-controlled computer applications.
- Facial emotion recognition.
- Interactive Augmented Reality experiences.
- Browser-based real-time gesture recognition.
- Performance evaluation and recognition accuracy analysis.

## 🎓 Learning Outcomes

This project demonstrates practical application of:

- Python programming.
- Computer vision fundamentals.
- Real-time image processing.
- Hand landmark detection.
- Gesture classification algorithms.
- Webcam integration.
- Git and GitHub version control.
- Modular project development.

## 👩‍💻 About the Developer

**Rizwana Pathikonda**

B.Tech – Computer Science and Engineering  
Aspiring AI/ML Engineer

Interested in Artificial Intelligence, Machine Learning, Computer Vision, and building practical AI-powered applications.

**GitHub:** [rizwana-28](https://github.com/rizwana-28)

**Project:** [VisionX – AI Gesture Project](https://github.com/rizwana-28/AI--Gesture-Project)

---

## 📌 Project Status

**Currently Under Development 🚧**

The initial real-time hand tracking and gesture recognition modules have been implemented and tested. Advanced gesture interaction, facial emotion recognition, AR functionality, and web deployment are planned for future development.

<p align="center">
  <strong>Building intelligent interactions, one gesture at a time. 🚀</strong>
</p>
