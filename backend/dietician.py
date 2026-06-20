def generate_diet_plan(data):
    height_m = data.height_cm / 100
    bmi = data.weight_kg / (height_m ** 2)

    if data.goal.lower() == "weight loss":
        plan = [
            "Breakfast: Oats with banana",
            "Lunch: Grilled chicken with vegetables",
            "Snack: Apple or nuts",
            "Dinner: Salad with boiled eggs"
        ]
    elif data.goal.lower() == "muscle gain":
        plan = [
            "Breakfast: Eggs and brown bread",
            "Lunch: Rice with chicken or fish",
            "Snack: Protein shake",
            "Dinner: Sweet potato with paneer/chicken"
        ]
    else:
        plan = [
            "Breakfast: Healthy balanced meal",
            "Lunch: Rice/chapati with protein",
            "Snack: Fruits",
            "Dinner: Light meal with vegetables"
        ]

    return {
        "name": data.name,
        "bmi": round(bmi, 2),
        "goal": data.goal,
        "diet_plan": plan
    }