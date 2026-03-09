import cv2
import numpy as np

def calculate_lighting(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)

    if brightness < 50:
        status = "Too Dark"
    elif brightness > 200:
        status = "Too Bright"
    else:
        status = "Good"

    return brightness, status