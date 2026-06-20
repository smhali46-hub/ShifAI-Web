from workout.voice_coach import speak
import cv2
import math
import time
from ultralytics import YOLO
from auth.session_manager import get_current_user
from workout.progress_tracker import save_progress

model = YOLO("yolov8n-pose.pt")

user_name, user_file = get_current_user()
print(f"Current User: {user_name}")

cap = cv2.VideoCapture(0)

start_time = time.time()

counts = {
    "Squat": 0,
    "Push-up": 0,
    "Bicep Curl": 0
}

stages = {
    "Squat": None,
    "Push-up": None,
    "Bicep Curl": None
}

current_exercise = "Detecting..."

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

    results = model(frame, verbose=False)
    annotated = results[0].plot()

    try:
        keypoints = results[0].keypoints.xy[0]

        shoulder = keypoints[5]
        elbow = keypoints[7]
        wrist = keypoints[9]
        hip = keypoints[11]
        knee = keypoints[13]
        ankle = keypoints[15]

        elbow_angle = calculate_angle(shoulder, elbow, wrist)
        knee_angle = calculate_angle(hip, knee, ankle)
        body_angle = calculate_angle(shoulder, hip, knee)

        # Push-up Detection - body almost horizontal
        if body_angle < 100:
            current_exercise = "Push-up"

        if elbow_angle > 145:
            stages["Push-up"] = "up"

        if elbow_angle < 100 and stages["Push-up"] == "up":
            stages["Push-up"] = "down"
            counts["Push-up"] += 1
            speak(f"Good push up. Count {counts['Push-up']}")

        # Squat Detection - knee bending
        elif knee_angle < 150:
            current_exercise = "Squat"

        if knee_angle > 155:
            stages["Squat"] = "up"

        if knee_angle < 110 and stages["Squat"] == "up":
            stages["Squat"] = "down"
            counts["Squat"] += 1
            speak(f"Good squat. Count {counts['Squat']}")

# Bicep Curl Detection
        elif elbow_angle < 160:
            current_exercise = "Bicep Curl"

        if elbow_angle > 145:
            stages["Bicep Curl"] = "down"

        if elbow_angle < 70 and stages["Bicep Curl"] == "down":
            stages["Bicep Curl"] = "up"
            counts["Bicep Curl"] += 1
            speak(f"Good curl. Count {counts['Bicep Curl']}")

        cv2.putText(annotated, f"User: {user_name}", (30, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        cv2.putText(annotated, f"Time: {elapsed_time}s", (30, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        cv2.putText(annotated, f"Exercise: {current_exercise}", (30, 120),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        cv2.putText(annotated, f"Squats: {counts['Squat']}", (30, 170),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        cv2.putText(annotated, f"Push-ups: {counts['Push-up']}", (30, 210),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        cv2.putText(annotated, f"Bicep Curls: {counts['Bicep Curl']}", (30, 250),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

    except:
        pass

    cv2.imshow("ShifAI Auto Exercise Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

total_time = int(time.time() - start_time)
total_reps = sum(counts.values())

print("\n========== ShifAI Workout Summary ==========")
print(f"User: {user_name}")
print(f"Duration: {total_time} seconds")
print(f"Squats: {counts['Squat']}")
print(f"Push-ups: {counts['Push-up']}")
print(f"Bicep Curls: {counts['Bicep Curl']}")
print(f"Total Reps: {total_reps}")
print("============================================")

for exercise, reps in counts.items():
    if reps > 0:
        save_progress(exercise, reps, user_file)

print("Auto-detection session saved.")
from workout.session_report import save_session_report
save_session_report(user_name, total_time, counts)
speak(f"Workout completed. Total reps {total_reps}")