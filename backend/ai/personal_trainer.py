import pandas as pd
import os
from session_manager import get_current_user

user_name, user_file = get_current_user()

print("\n🤖 ShifAI Personal Trainer")

if not os.path.exists(user_file):
    print("No workout data found.")
else:
    try:
        df = pd.read_csv(
            user_file,
            header=None,
            names=["Date", "Exercise", "Reps", "Calories"]
        )
    except pd.errors.EmptyDataError:
        print("Workout file is empty. Please complete one workout first.")
        exit()

    df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
    df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

    total_reps = int(df["Reps"].sum())
    total_calories = round(df["Calories"].sum(), 2)

    if len(df) > 0:
        best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
    else:
        best_exercise = "N/A"

    print(f"\nHello {user_name}, here is your AI fitness advice:")
    print(f"- Your total reps: {total_reps}")
    print(f"- Your workout calories burned: {total_calories}")
    print(f"- Your strongest exercise: {best_exercise}")

    if total_reps < 100:
        print("- Advice: Focus on consistency. Try to reach 100 total reps.")
    elif total_reps < 500:
        print("- Advice: Good progress. Increase your daily target slowly.")
    else:
        print("- Advice: Excellent performance. You can add advanced workouts.")

    if total_calories < 50:
        print("- Tip: Add more squats, push-ups, or cardio to burn more calories.")
    else:
        print("- Tip: Your calorie burn is improving. Keep going!")