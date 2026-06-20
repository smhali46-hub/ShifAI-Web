import json
import os
from session_manager import get_current_user

def set_weight_goal():
    user_name, user_file = get_current_user()
    safe_name = user_name.replace(" ", "_")

    goal_file = f"users/{safe_name}_weight_goal.json"

    current_weight = float(input("Enter current weight in kg: "))
    target_weight = float(input("Enter target weight in kg: "))

    data = {
        "current_weight": current_weight,
        "target_weight": target_weight
    }

    with open(goal_file, "w") as file:
        json.dump(data, file, indent=4)

    print("Weight goal saved successfully.")