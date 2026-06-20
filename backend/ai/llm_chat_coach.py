import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
from session_manager import get_current_user

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

user_name, user_file = get_current_user()

summary = "No workout data found."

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
        User Name: {user_name}
        Total Reps: {total_reps}
        Total Workout Calories Burned: {total_calories}
        Best Exercise: {best_exercise}
        """
    except:
        pass

print("\n🤖 ShifAI LLM Chat Coach")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("ShifAI: Stay strong. See you next workout!")
        break

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are ShifAI, a helpful AI fitness coach. "
                    "Give safe, practical, beginner-friendly fitness and diet advice. "
                    "Use the user's workout history when useful. "
                    "Do not give medical diagnosis."
                )
            },
            {
                "role": "user",
                "content": f"Workout history:\n{summary}\n\nQuestion:\n{question}"
            }
        ]
    )

    print("\nShifAI:", response.choices[0].message.content)