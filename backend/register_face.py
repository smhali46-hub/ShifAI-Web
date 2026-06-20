import cv2
import os
from session_manager import login_user

user_name, user_file = login_user()
safe_name = user_name.replace(" ", "_")

os.makedirs("faces", exist_ok=True)

cap = cv2.VideoCapture(0)

print("Look at camera. Press SPACE to save face.")
print("Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Register Face - ShifAI", frame)
    key = cv2.waitKey(1)

    if key == ord(" "):
        path = f"faces/{safe_name}.jpg"
        cv2.imwrite(path, frame)
        print(f"Face registered for {user_name}: {path}")
        break

    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()