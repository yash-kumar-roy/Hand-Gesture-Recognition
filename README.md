# Real-Time Static Hand Gesture Recognition

**Author:** Yash Kumar Roy  

## 🎯 Objective
This project implements a real-time hand gesture recognition system using a webcam.  
It recognizes **four static gestures**:
- Open Palm
- Fist
- Peace Sign (V-sign)
- Thumbs Up

---

## ⚙️ Technology Justification
- **Mediapipe**: Best choice for hand landmark detection (high accuracy, lightweight, real-time).  
- **OpenCV**: Handles video input/output and drawing overlays.  
- **Numpy**: Used for vector calculations in gesture logic.

---

## 🧠 Gesture Logic
Gestures are recognized by analyzing landmark positions:  
- **Open Palm** → All fingertips above their lower joints.  
- **Fist** → All fingertips below their lower joints.  
- **Peace Sign** → Index & middle extended, others folded.  
- **Thumbs Up** → Thumb extended sideways, others folded.  

---

## 🚀 Setup & Execution
1. Clone this repo:
   ```bash
   git clone https://github.com/yash-kumar-roy/hand-gesture-recognition.git
   cd hand-gesture-recognition
