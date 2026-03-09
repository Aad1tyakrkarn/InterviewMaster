import numpy as np

# Indices for left and right eye landmarks (MediaPipe)
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def calculate_ear(landmarks, eye_indices, frame_width, frame_height):
    points = []

    for idx in eye_indices:
        x = int(landmarks[idx].x * frame_width)
        y = int(landmarks[idx].y * frame_height)
        points.append((x, y))

    p2_p6 = np.linalg.norm(np.array(points[1]) - np.array(points[5]))
    p3_p5 = np.linalg.norm(np.array(points[2]) - np.array(points[4]))
    p1_p4 = np.linalg.norm(np.array(points[0]) - np.array(points[3]))

    ear = (p2_p6 + p3_p5) / (2.0 * p1_p4)
    return ear