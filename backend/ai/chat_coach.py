import pandas as pd
import os
from session_manager import get_current_user

user_name, user_file = get_current_user()

print("\n🤖 ShifAI Chat Coach")
print("Ask me fitness questions. Type 'exit' to stop.")

if os.path.exists(user_file):
    try:
        df = pd.read_csv(
            user_file,
            header=None,
            names=["Date", "Exercise", "Reps", "Calories"]
        )
        df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
        df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

        total_reps = int(df["Reps"].sum())
        total_calories = round(df["Calories"].sum(), 2)
        best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
    except:
        total_reps = 0
        total_calories = 0
        best_exercise = "N/A"
else:
    total_reps = 0
    total_calories = 0
    best_exercise = "N/A"

while True:
    question = input("\nYou: ").lower()

    if question == "exit":
        print("ShifAI: Stay strong. See you next workout!")
        break

    elif "lose weight" in question or "weight loss" in question:
        print(f"ShifAI: You burned {total_calories} workout calories. Add cardio and keep your food calories controlled.")

    elif "muscle" in question:
        print(f"ShifAI: Your strongest exercise is {best_exercise}. Add progressive reps weekly for muscle growth.")

    elif "progress" in question:
        print(f"ShifAI: You completed {total_reps} total reps. Keep improving step by step.")

    elif "diet" in question or "food" in question:
        print("ShifAI: Focus on protein, vegetables, water, and avoid excess sugar.")

    elif "best exercise" in question:
        print(f"ShifAI: Your best exercise is {best_exercise}.")

    else:
        print("ShifAI: Stay consistent. Train regularly, eat properly, and track your progress.")