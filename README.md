# 🚦 Smart Traffic Signal System (Camera-Based)

A camera-based intelligent traffic signal system that dynamically assigns
RED signal duration based on real-time vehicle density using computer vision.

## 🔍 Problem
Traditional traffic signals operate on fixed timers and do not adapt to
real-time traffic conditions, leading to unnecessary waiting and congestion.

## 💡 Solution
This system uses a live camera feed to:
- Detect vehicles using computer vision
- Count vehicle density during the RED phase
- Assign a fixed RED duration based on traffic density
- Switch to GREEN once the RED timer expires

Vehicle counting is stabilized using short-term averaging to reduce noise
and false detection.

## 🛠️ Technologies Used
- Python
- OpenCV
- Computer Vision
- Real-time video processing

## 📂 Project Structure
- `main.py` – Main application entry point  
- `camera.py` – Camera initialization  
- `detector.py` – Vehicle detection logic  
- `signal_logic.py` – Traffic signal decision logic  
- `ui.py` – Traffic signal UI  
- `config.py` – System configuration  
- `experiments/` – Development and testing scripts  

## ▶️ How to Run
```bash
pip install -r requirements.txt
python main.py
