import numpy as np

def calculate_posture(pose_landmarks, frame_width, frame_height):
    left_shoulder = pose_landmarks[11]
    right_shoulder = pose_landmarks[12]
    nose = pose_landmarks[0]

    ls_x = left_shoulder.x * frame_width
    ls_y = left_shoulder.y * frame_height

    rs_x = right_shoulder.x * frame_width
    rs_y = right_shoulder.y * frame_height

    shoulder_diff = abs(ls_y - rs_y)

    if shoulder_diff > 20:
        status = "Unstable"
    else:
        status = "Stable"

    return shoulder_diff, status