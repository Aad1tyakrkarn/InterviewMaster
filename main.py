import mediapipe as mp
print("MediaPipe file:", mp.__file__)
print("Has solutions:", hasattr(mp, "solutions"))

import cv2
import mediapipe as mp
import time

from lighting import calculate_lighting
from blink import calculate_ear, LEFT_EYE, RIGHT_EYE
from posture import calculate_posture
from logger import log_data
from eye_tracking import get_eye_direction
from ultralytics import YOLO


mp_face_mesh = mp.solutions.face_mesh
mp_pose = mp.solutions.pose

face_mesh = mp_face_mesh.FaceMesh(
    refine_landmarks=True
)
pose = mp_pose.Pose()
yolo_model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

blink_count = 0
blink_threshold = 0.2
blink_cooldown = 0

eye_direction = "Not Detected"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_height, frame_width = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # FACE MESH
    face_results = face_mesh.process(rgb)
    face_detected = False

    if face_results.multi_face_landmarks:
        face_detected = True
        landmarks = face_results.multi_face_landmarks[0].landmark
        eye_direction = get_eye_direction(landmarks, frame_width, frame_height)

        left_ear = calculate_ear(landmarks, LEFT_EYE, frame_width, frame_height)
        right_ear = calculate_ear(landmarks, RIGHT_EYE, frame_width, frame_height)
        ear = (left_ear + right_ear) / 2.0

        if ear < blink_threshold and blink_cooldown == 0:
            blink_count += 1
            blink_cooldown = 10

    if blink_cooldown > 0:
        blink_cooldown -= 1

    # POSE
    pose_results = pose.process(rgb)
    posture_status = "Not Detected"

    if pose_results.pose_landmarks:
        pose_landmarks = pose_results.pose_landmarks.landmark
        _, posture_status = calculate_posture(pose_landmarks, frame_width, frame_height)

    # LIGHTING
    brightness, lighting_status = calculate_lighting(frame)
    
    # YOLO Object Detection
    results = yolo_model(frame, verbose=False)

    phone_detected = False
    person_count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = yolo_model.names[cls]

            if label == "cell phone":
                phone_detected = True

            if label == "person":
                person_count += 1
                
    multiple_people = person_count > 1

    # LOG DATA
    log_data({
        "face_detected": face_detected,
        "blink_count": blink_count,
        "lighting": lighting_status,
        "posture": posture_status,
        "eye_direction": eye_direction,
        "phone_detected": phone_detected,
        "person_count": person_count,
        "multiple_people": multiple_people
        
    })

    cv2.putText(frame, f"Blinks: {blink_count}", (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.putText(frame, f"Lighting: {lighting_status}", (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.putText(frame, f"Posture: {posture_status}", (30, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    
    cv2.putText(frame, f"Eye: {eye_direction}", (30, 160),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)
    
    cv2.putText(frame, f"Phone: {phone_detected}", (30, 200),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    
    cv2.putText(frame, f"People: {person_count}", (30, 240),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)
    
    if multiple_people:
        cv2.putText(frame, "WARNING: Multiple People Detected", (30, 280),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)

    cv2.imshow("InterviewMaster Vision", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()