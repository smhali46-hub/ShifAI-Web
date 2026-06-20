import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
from auth.session_manager import get_current_user

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

user_name, user_file = get_current_user()
safe_name = user_name.replace(" ", "_")
plan_file = f"users/{safe_name}_workout_plan.txt"

summary = "No workout history found."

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

        summary = f"""
User: {user_name}
Total Reps: {total_reps}
Workout Calories Burned: {total_calories}
Best Exercise: {best_exercise}
"""
    except:
        pass

print("\n📋 ShifAI AI Workout Plan Generator")

goal = input("Enter goal (Weight Loss / Muscle Gain / Fitness): ")
level = input("Enter level (Beginner / Intermediate / Advanced): ")
days = input("How many days per week? ")

prompt = f"""
Create a safe weekly workout plan for this user.

User workout history:
{summary}

Goal: {goal}
Level: {level}
Days per week: {days}

Use only simple exercises:
- Squat
- Push-up
- Bicep Curl
- Walking
- Rest
- Stretching

Give day-wise plan with sets, reps, and short tips.
Keep it beginner-friendly and practical.
"""

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "system",
            "content": "You are ShifAI, a helpful and safe AI fitness coach."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)

plan = response.choices[0].message.content

print("\n--- Your ShifAI Workout Plan ---\n")
print(plan)

with open(plan_file, "w", encoding="utf-8") as file:
    file.write(plan)

print(f"\nWorkout plan saved to: {plan_file}")