import csv
from datetime import datetime
import os

def calculate_calories(exercise, reps):
    rates = {
        "Bicep Curl": 0.25,
        "Squat": 0.45,
        "Push-up": 0.35
    }
    return round(reps * rates.get(exercise, 0.30), 2)

def save_progress(exercise, reps, file_path="progress.csv"):
    calories = calculate_calories(exercise, reps)
    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Exercise", "Reps", "Calories"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            exercise,
            reps,
            calories
        ])

    print(f"Progress saved to {file_path}. Calories burned: {calories}")