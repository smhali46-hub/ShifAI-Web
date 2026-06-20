import json
import os
from session_manager import get_current_user

def set_daily_goal():
    user_name, user_file = get_current_user()
    safe_name = user_name.replace(" ", "_")

    goal_file = f"users/{safe_name}_goal.json"

    reps_goal = int(input("Enter daily reps goal: "))
    calories_goal = float(input("Enter daily workout calories goal: "))

    goal_data = {
        "daily_reps_goal": reps_goal,
        "daily_calories_goal": calories_goal
    }

    with open(goal_file, "w") as file:
        json.dump(goal_data, file)

    print("Daily goal saved successfully.")