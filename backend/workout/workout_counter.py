import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
import cv2
import math
import time
from ultralytics import YOLO
from auth.session_manager import get_current_user
from workout.progress_tracker import save_progress
from workout.voice_coach import speak
from workout.workout_settings import get_workout_settings
from workout.form_feedback import bicep_feedback

model = YOLO("yolov8n-pose.pt")
user_name, user_file = get_current_user()

if user_name is None:
    print("Please login from main_app.py first.")
    exit()
target_reps, target_time = get_workout_settings("Bicep Curl")

cap = cv2.VideoCapture(0)

counter = 0
stage = None
start_time = time.time()

def calculate_angle(a, b, c):
    angle = math.degrees(
        math.atan2(c[1]-b[1], c[0]-b[0]) -
        math.atan2(a[1]-b[1], a[0]-b[0])
    )
    angle = abs(angle)
    if angle > 180:
        angle = 360 - angle
    return angle

while True:
    ret, frame = cap.read()
    if not ret:
        break

    elapsed_time = int(time.time() - start_time)
    remaining_time = max(target_time - elapsed_time, 0)

    results = model(frame, verbose=False)
    annotated = results[0].plot()

    feedback = "Show your full arm"

    try:
        keypoints = results[0].keypoints.xy[0]

        shoulder = keypoints[5]
        elbow = keypoints[7]
        wrist = keypoints[9]

        elbow_angle = calculate_angle(shoulder, elbow, wrist)

        feedback = bicep_feedback(elbow_angle)

        if elbow_angle > 145:
            stage = "down"
            feedback = "Ready"

        if elbow_angle < 70 and stage == "down":
            stage = "up"
            counter += 1
            feedback = "Good curl!"
            speak(f"Good curl. Count {counter}")

        cv2.putText(annotated, f"Bicep Curls: {counter}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255,255,255), 3)

        cv2.putText(annotated, f"Target: {target_reps}", (30, 95),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.putText(annotated, f"Time Left: {remaining_time}s", (30, 135),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.putText(annotated, f"Elbow Angle: {int(elbow_angle)}", (30, 175),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.putText(annotated, f"Feedback: {feedback}", (30, 220),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    except:
        pass

    cv2.imshow("ShifAI Bicep Curl Counter", annotated)

    if counter >= target_reps:
        speak("Target completed. Great job.")
        break

    if elapsed_time >= target_time:
        speak("Time completed. Workout finished.")
        break

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

save_progress("Bicep Curl", counter, user_file)