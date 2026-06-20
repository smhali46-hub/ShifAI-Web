import csv
import os
from datetime import datetime

def save_session_report(user_name, duration, counts):
    os.makedirs("sessions", exist_ok=True)

    safe_name = user_name.replace(" ", "_")
    file_path = f"sessions/{safe_name}_sessions.csv"

    file_exists = os.path.exists(file_path)

    total_reps = sum(counts.values())

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "User",
                "Duration Seconds",
                "Squats",
                "Push-ups",
                "Bicep Curls",
                "Total Reps"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            user_name,
            duration,
            counts.get("Squat", 0),
            counts.get("Push-up", 0),
            counts.get("Bicep Curl", 0),
            total_reps
        ])

    print(f"Session report saved: {file_path}")