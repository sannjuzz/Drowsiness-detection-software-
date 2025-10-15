# Drowsiness-detection-software-
# 💤 Drowsiness Detection System (Hardware + Software Integration)

This project is a **real-time driver drowsiness detection system** built using **Python**, **OpenCV**, and **dlib**, integrated with **Raspberry Pi** hardware for live alerts.  
It continuously monitors the driver’s eyes and triggers a **buzzer alarm** when drowsiness is detected.

---

## ⚙️ Project Overview

The system detects drowsiness by calculating the **Eye Aspect Ratio (EAR)** using facial landmarks.  
If the eyes remain closed beyond a specific threshold, the system activates a **buzzer** to alert the driver.

This project consists of two main components:
1. **Software Part** – Eye-tracking and drowsiness detection using computer vision.  
2. **Hardware Part** – Raspberry Pi connected with a **buzzer module** for real-world alerts.

---

## 🧠 Software Features

- Real-time face and eye detection using **dlib**’s 68-point landmark model.  
- Computes **EAR (Eye Aspect Ratio)** to determine eye closure.  
- Alerts the driver via on-screen message and buzzer.  
- Simple **Tkinter GUI** for start/stop control.  
- Threading ensures smooth GUI and camera feed operation.

---

## 🧰 Hardware Components

| Component | Description |
|------------|-------------|
| **Raspberry Pi (Model 3/4)** | Acts as the main controller running the software. |
| **USB Camera** | Captures live video of the driver’s face. |
| **Buzzer Module** | Provides an audible alert when drowsiness is detected. |
| **Jumper Wires** | Used for GPIO connections. |

### 🔌 Hardware Connections

| Component | GPIO Pin |
|------------|-----------|
| **Buzzer (positive)** | GPIO 24 (BCM) |
| **Buzzer (ground)** | GND |

---

## 💻 Software Requirements

- Python 3.x  
- OpenCV  
- dlib  
- NumPy  
- SciPy  
- Tkinter  
- RPi.GPIO  

Install dependencies:

```bash
pip install opencv-python dlib numpy scipy
```

> Note: `RPi.GPIO` comes pre-installed on Raspberry Pi OS.

You also need the pretrained **facial landmark model**:
```
shape_predictor_68_face_landmarks.dat
```

Place it in the same directory as `eye.py`.

---

## ▶️ How to Run

1. Connect the buzzer to Raspberry Pi GPIO 24.  
2. Place the `shape_predictor_68_face_landmarks.dat` file in the project folder.  
3. Run the Python script:

```bash
python3 eye.py
```

4. In the Tkinter window, click **Start** to begin detection.  
5. The camera feed will open — if drowsiness is detected, a **“DROWSINESS ALERT!”** will appear and the **buzzer will sound**.  
6. Press **Stop** or **Q** to end the process.

---

## 🧮 Working Principle

1. The webcam captures the driver’s face.  
2. Facial landmarks are extracted using **dlib’s shape predictor**.  
3. The **Eye Aspect Ratio (EAR)** is calculated:
   \[
   EAR = \frac{(A + B)}{2C}
   \]
   where *A*, *B*, and *C* are distances between key eye landmarks.  
4. When EAR < **0.25** for **10 consecutive frames**, the system identifies **drowsiness**.  
5. The buzzer is activated for 5 seconds to alert the driver.

---

## 🧩 GUI Preview

The interface allows you to easily start or stop detection:

| Button | Function |
|--------|-----------|
| **Start** | Begins live video analysis |
| **Stop** | Stops detection and resets buzzer |
| **Status Label** | Displays current driver state — *Awake / Drowsy / Stopped* |

---

## 📡 Applications

- Driver fatigue detection  
- Industrial safety monitoring  
- Student attention tracking systems  
- Smart vehicle monitoring

---

## 🛠️ Future Enhancements

- Integration with IoT dashboard or mobile alert.  
- Adding sound/vibration pattern selection.  
- Real-time cloud data logging for long drives.  
- Using IR camera for night detection.

---

## 👨‍💻 Author

**Sanjay Kumar P**  
*B.Tech – Computer Science and Engineering*  
APJ Abdul Kalam Technological University  
