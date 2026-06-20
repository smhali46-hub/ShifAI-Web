import json
import os
from session_manager import get_current_user

def setup_profile():
    user_name, user_file = get_current_user()
    safe_name = user_name.replace(" ", "_")
    profile_file = f"users/{safe_name}_profile.json"

    print("\n===== ShifAI User Profile =====")

    age = int(input("Enter age: "))
    height = float(input("Enter height in cm: "))
    weight = float(input("Enter weight in kg: "))

    print("Goal Options:")
    print("1. Weight Loss")
    print("2. Muscle Gain")
    print("3. Maintain Fitness")

    choice = input("Select goal: ")

    if choice == "1":
        goal = "Weight Loss"
    elif choice == "2":
        goal = "Muscle Gain"
    else:
        goal = "Maintain Fitness"

    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)

    profile = {
        "name": user_name,
        "age": age,
        "height_cm": height,
        "weight_kg": weight,
        "goal": goal,
        "bmi": bmi
    }

    with open(profile_file, "w") as file:
        json.dump(profile, file, indent=4)

    print("Profile saved successfully.")
    print("BMI:", bmi)