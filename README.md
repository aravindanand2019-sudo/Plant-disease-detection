# 🌿 Flora EXp — Plant Disease Detection System

<p align="center">
  <img src="logo.png" alt="Flora EXp Logo" width="300"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python"/>
  <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-purple?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Tkinter-GUI-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Flask-Web%20App-black?style=for-the-badge&logo=flask"/>
</p>

---

## 📌 About the Project

**Flora EXp** is an AI-powered plant disease detection system that uses **YOLOv8 (You Only Look Once)** object detection to identify diseases in crop leaf images. The system supports multiple crops and provides real-time detection with high confidence, helping farmers and agricultural experts with **early diagnosis** to reduce crop loss.

---

## 🌾 Supported Crops

| Crop | Diseases Detected |
|------|-------------------|
| 🍅 Tomato | Late Blight, Leaf Mold, Mosaic Virus, Septoria Leaf, Target Spot, Yellow Leaf Curl |
| 🌾 Paddy | Detected via custom YOLOv8 model |
| 🌽 Maize | Detected via custom YOLOv8 model |
| 🌶️ Chilli | Detected via custom YOLOv8 model |

---

## 🖥️ Features

- 🔍 **Real-time disease detection** using custom-trained YOLOv8 models
- 🖼️ **Tkinter GUI** with animated splash screen and gradient background
- 🌐 **Flask web interface** for image upload and processing
- 📂 **Disease viewer** — browse known diseases and their sample images per crop
- 🎯 **Confidence threshold** set at 0.5 for accurate predictions
- 🧠 Trained on custom datasets for each crop type

---

## 📁 Project Structure

```
Flora-EXp/
│
├── crop_detection_app.py   # Main Tkinter GUI application
├── display.py              # Disease image viewer by crop
├── app.py                  # Flask web application
├── run_yolo.bat            # Batch script to run YOLO detection
├── pyproject.toml          # Project configuration
├── logo.png                # App logo
├── 7.gif / 8.gif           # UI animation assets
├── yolo/                   # YOLOv8 model files
│   ├── yolov8m_custom(tomato).pt
│   ├── yolov8m_custom(paddy).pt
│   ├── yolov8m_custom(maize).pt
│   └── yolov8m_custom(chilli).pt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/flora-exp.git
cd flora-exp
```

### 2. Create and activate a virtual environment
```bash
conda create -n yolov8_custom python=3.10
conda activate yolov8_custom
```

### 3. Install dependencies
```bash
pip install ultralytics
pip install flask
pip install pillow
pip install tkinter
```

### 4. Run the application
```bash
python crop_detection_app.py
```

---

## 🚀 How It Works

1. Launch the app — an animated splash screen appears
2. Click **"Ignite"** to enter the main application
3. **Select a crop** from the dropdown (Tomato, Paddy, Maize, Chilli)
4. **Enter the path** to your leaf image
5. Click **"Detect"** — the YOLOv8 model runs and displays the result with bounding boxes and disease labels

---

---

## 📥 Download Models

> The YOLOv8 custom-trained model files are too large for GitHub. Download them from Google Drive and place them in the `yolo/` folder.

| Crop | Model File | Download |
|------|------------|----------|
| 🍅 Tomato | `yolov8m_custom(tomato).pt` | [Download](https://drive.google.com/drive/folders/1NHYfV3LU9Ld0vqzXKoC2TPomux8fYE9a?usp=drive_link) |
| 🌾 Paddy | `yolov8m_custom(paddy).pt` | [Download](https://drive.google.com/drive/folders/1NHYfV3LU9Ld0vqzXKoC2TPomux8fYE9a?usp=drive_link) |
| 🌽 Maize | `yolov8m_custom(maize).pt` | [Download](https://drive.google.com/drive/folders/1NHYfV3LU9Ld0vqzXKoC2TPomux8fYE9a?usp=drive_link) |
| 🌶️ Chilli | `yolov8m_custom(chilli).pt` | [Download](https://drive.google.com/drive/folders/1NHYfV3LU9Ld0vqzXKoC2TPomux8fYE9a?usp=drive_link) |

---

## 🧠 Model Details

- **Architecture:** YOLOv8m (Medium) — custom trained
- **Task:** Object Detection
- **Confidence:** 0.5
- **Framework:** [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- Separate `.pt` model files trained for each crop

---

## 📸 Sample Detection

| Healthy Leaf | Diseased Leaf |
|---|---|
| ![Healthy](lb1.jpeg) | ![Diseased](m4.jpeg) |

---

## 👨‍💻 Developer

**Aravind Anand**
B.E. Computer Science & Engineering
Coimbatore Institute of Technology

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/aravind-anand-370180385/)

---

## 📄 License

This project is intended for educational and research purposes.
