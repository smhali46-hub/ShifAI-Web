import cv2
import os
from deepface import DeepFace
from session_manager import save_session

FACES_FOLDER = "faces"
TEMP_IMAGE = "temp_login.jpg"

if not os.path.exists(FACES_FOLDER):
    print("No face folder found. Please register face first.")
    exit()

registered_faces = [
    file for file in os.listdir(FACES_FOLDER)
    if file.lower().endswith((".jpg", ".jpeg", ".png"))
]

if len(registered_faces) == 0:
    print("No registered faces found. Please register face first.")
    exit()

cap = cv2.VideoCapture(0)

print("Look at camera. Press SPACE to login by face.")
print("Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("ShifAI Face Login", frame)
    key = cv2.waitKey(1)

    if key == ord(" "):
        cv2.imwrite(TEMP_IMAGE, frame)
        matched_user = None

        for face_file in registered_faces:
            face_path = os.path.join(FACES_FOLDER, face_file)

            try:
                result = DeepFace.verify(
                    img1_path=TEMP_IMAGE,
                    img2_path=face_path,
                    enforce_detection=False
                )

                if result["verified"]:
                    matched_user = os.path.splitext(face_file)[0].replace("_", " ")
                    break

            except Exception as e:
                print("Face check error:", e)

        if matched_user:
            save_session(matched_user)
            print(f"Face login successful. Welcome {matched_user}")
        else:
            print("Face not recognized.")

        break

    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

if os.path.exists(TEMP_IMAGE):
    os.remove(TEMP_IMAGE)
    