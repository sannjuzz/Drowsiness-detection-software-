import cv2
import dlib
import numpy as np
import RPi.GPIO as GPIO
import time
import threading
import tkinter as tk
from tkinter import Label, Button
from scipy.spatial import distance

# Setup GPIO for buzzer
BUZZER_PIN = 24  # GPIO 24 (BCM)
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)
GPIO.output(BUZZER_PIN, GPIO.LOW)

# Load facial landmark detector
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Indices for eye landmarks
LEFT_EYE = list(range(36, 42))
RIGHT_EYE = list(range(42, 48))

# Function to calculate Eye Aspect Ratio (EAR)
def eye_aspect_ratio(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)

# Drowsiness detection variables
EAR_THRESHOLD = 0.25
EAR_CONSEC_FRAMES = 10
COUNTER = 0
running = False

# Tkinter UI setup
root = tk.Tk()
root.title("Drowsiness Detection System")
root.geometry("500x300")
root.configure(bg="#2C3E50")

label_status = Label(root, text="Status: Stopped", font=("Arial", 14), bg="#2C3E50", fg="white")
label_status.pack(pady=20)

def start_detection():
    global running, COUNTER
    running = True
    cap = cv2.VideoCapture(0)
    
    while running:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector(gray)
        
        for face in faces:
            landmarks = predictor(gray, face)
            left_eye = np.array([(landmarks.part(n).x, landmarks.part(n).y) for n in LEFT_EYE])
            right_eye = np.array([(landmarks.part(n).x, landmarks.part(n).y) for n in RIGHT_EYE])

            left_EAR = eye_aspect_ratio(left_eye)
            right_EAR = eye_aspect_ratio(right_eye)
            avg_EAR = (left_EAR + right_EAR) / 2.0
            
            if avg_EAR < EAR_THRESHOLD:
                COUNTER += 1
                if COUNTER >= EAR_CONSEC_FRAMES:
                    cv2.putText(frame, "DROWSINESS ALERT!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                    GPIO.output(BUZZER_PIN, GPIO.HIGH)
                    label_status.config(text="Status: Drowsy!", fg="red")
                    time.sleep(5)
            else:
                COUNTER = 0
                GPIO.output(BUZZER_PIN, GPIO.LOW)
                label_status.config(text="Status: Awake", fg="green")
            
            for (x, y) in left_eye:
                cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)
            for (x, y) in right_eye:
                cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)
        
        cv2.imshow("Drowsiness Detection", frame)
        
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    GPIO.output(BUZZER_PIN, GPIO.LOW)

def start_thread():
    global running
    if not running:
        thread = threading.Thread(target=start_detection)
        thread.start()

def stop_detection():
    global running
    running = False
    label_status.config(text="Status: Stopped", fg="white")
    GPIO.output(BUZZER_PIN, GPIO.LOW)

button_start = Button(root, text="Start", command=start_thread, font=("Arial", 12), bg="#27AE60", fg="white", width=10)
button_start.pack(pady=10)

button_stop = Button(root, text="Stop", command=stop_detection, font=("Arial", 12), bg="#E74C3C", fg="white", width=10)
button_stop.pack(pady=10)

root.mainloop()
GPIO.cleanup()
