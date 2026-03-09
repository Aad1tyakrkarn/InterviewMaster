# from collections import deque
# import numpy as np

# # Keep last 5 frames
# horizontal_history = deque(maxlen=5)
# vertical_history = deque(maxlen=5)

# def get_eye_direction(landmarks, frame_width, frame_height):
#     left_corner = landmarks[33]
#     right_corner = landmarks[133]
#     iris = landmarks[468]

#     top_lid = landmarks[159]
#     bottom_lid = landmarks[145]

#     lc_x = left_corner.x * frame_width
#     rc_x = right_corner.x * frame_width
#     iris_x = iris.x * frame_width

#     top_y = top_lid.y * frame_height
#     bottom_y = bottom_lid.y * frame_height
#     iris_y = iris.y * frame_height

#     if (rc_x - lc_x) == 0 or (bottom_y - top_y) == 0:
#         return "Unknown"

#     horizontal_ratio = (iris_x - lc_x) / (rc_x - lc_x)
#     vertical_ratio = (iris_y - top_y) / (bottom_y - top_y)

#     # Store history
#     horizontal_history.append(horizontal_ratio)
#     vertical_history.append(vertical_ratio)

#     # Compute smoothed average
#     h_avg = np.mean(horizontal_history)
#     v_avg = np.mean(vertical_history)

#     # Wider stable thresholds
#     if h_avg < 0.30:
#         return "Looking Left"
#     elif h_avg > 0.70:
#         return "Looking Right"

#     if v_avg < 0.30:
#         return "Looking Up"
#     elif v_avg > 0.70:
#         return "Looking Down"

#     return "Looking Center"












def get_eye_direction(landmarks, frame_width, frame_height):
    # Horizontal landmarks (left eye)
    left_corner = landmarks[33]
    right_corner = landmarks[133]
    iris = landmarks[468]

    # Vertical landmarks
    top_lid = landmarks[159]
    bottom_lid = landmarks[145]

    # Convert to pixel coordinates
    lc_x = left_corner.x * frame_width
    rc_x = right_corner.x * frame_width
    iris_x = iris.x * frame_width

    top_y = top_lid.y * frame_height
    bottom_y = bottom_lid.y * frame_height
    iris_y = iris.y * frame_height

    # Avoid division errors
    if (rc_x - lc_x) == 0 or (bottom_y - top_y) == 0:
        return "Unknown"

    horizontal_ratio = (iris_x - lc_x) / (rc_x - lc_x)
    vertical_ratio = (iris_y - top_y) / (bottom_y - top_y)

    # Horizontal check
    if horizontal_ratio < 0.35:
        return "Looking Left"
    elif horizontal_ratio > 0.65:
        return "Looking Right"

    # Vertical check
    if vertical_ratio < 0.35:
        return "Looking Up"
    elif vertical_ratio > 0.65:
        return "Looking Down"

    return "Looking Center"