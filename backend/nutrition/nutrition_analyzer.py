import csv
import os
from datetime import datetime
from auth.session_manager import get_current_user

FOOD_DATABASE = {
    "egg": {"calories": 78, "protein": 6, "carbs": 1, "fat": 5},
    "banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0},
    "milk": {"calories": 150, "protein": 8, "carbs": 12, "fat": 8},
    "rice": {"calories": 200, "protein": 4, "carbs": 45, "fat": 1},
    "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
    "fish": {"calories": 180, "protein": 25, "carbs": 0, "fat": 8},
    "apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0},
    "oats": {"calories": 150, "protein": 5, "carbs": 27, "fat": 3},
    "bread": {"calories": 80, "protein": 3, "carbs": 15, "fat": 1},
    "biryani": {"calories": 450, "protein": 25, "carbs": 55, "fat": 15},
}

def analyze_food(food_text):
    food_text = food_text.lower()

    total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}
    found_items = []

    for food, values in FOOD_DATABASE.items():
        if food in food_text:
            found_items.append(food)
            for key in total:
                total[key] += values[key]

    return found_items, total

def save_nutrition(user_name, food_text, total):
    safe_name = user_name.replace(" ", "_")
    file_path = f"users/{safe_name}_nutrition.csv"

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Food", "Calories", "Protein", "Carbs", "Fat"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            food_text,
            total["calories"],
            total["protein"],
            total["carbs"],
            total["fat"]
        ])

    print(f"Nutrition saved to {file_path}")

user_name, user_file = get_current_user()

print("\n🍎 ShifAI AI Nutrition Analyzer")
food_text = input("Enter food item: ")

found_items, total = analyze_food(food_text)

print("\n--- Nutrition Result ---")

if len(found_items) == 0:
    print("Food not found in database.")
    print("Try: egg, banana, milk, rice, chicken, fish, apple, oats, bread, biryani")
else:
    print("Detected Food:", ", ".join(found_items))
    print("Calories:", total["calories"])
    print("Protein:", total["protein"], "g")
    print("Carbs:", total["carbs"], "g")
    print("Fat:", total["fat"], "g")

    save_nutrition(user_name, food_text, total)