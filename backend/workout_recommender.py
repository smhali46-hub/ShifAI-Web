def get_workout_plan(goal, bmi):
    goal = goal.lower()

    if goal == "weight loss":
        if bmi >= 25:
            return [
                "Monday: 30 Squats + 15 Push-ups",
                "Tuesday: 20-minute walking/cardio",
                "Wednesday: 25 Squats + 20 Bicep Curls",
                "Thursday: Rest or light stretching",
                "Friday: 30 Squats + 20 Push-ups",
                "Saturday: 30-minute walking/cardio",
                "Sunday: Rest Day"
            ]
        else:
            return [
                "Monday: 20 Squats + 10 Push-ups",
                "Tuesday: Light cardio",
                "Wednesday: 20 Bicep Curls",
                "Thursday: Rest",
                "Friday: Full body light workout",
                "Saturday: Walking",
                "Sunday: Rest"
            ]

    elif goal == "muscle gain":
        return [
            "Monday: 30 Bicep Curls + 20 Push-ups",
            "Tuesday: 40 Squats",
            "Wednesday: Rest",
            "Thursday: 35 Bicep Curls + 25 Push-ups",
            "Friday: 45 Squats",
            "Saturday: Full body workout",
            "Sunday: Rest"
        ]

    else:
        return [
            "Monday: 20 Squats",
            "Tuesday: 15 Push-ups",
            "Wednesday: 20 Bicep Curls",
            "Thursday: Rest",
            "Friday: Full body workout",
            "Saturday: Light cardio",
            "Sunday: Rest"
        ]


print("🏋️ ShifAI Workout Recommendation Engine")

height = float(input("Enter height in cm: "))
weight = float(input("Enter weight in kg: "))

print("\nChoose Goal:")
print("1. Weight Loss")
print("2. Muscle Gain")
print("3. Maintain Fitness")

choice = input("Select goal: ")

if choice == "1":
    goal = "weight loss"
elif choice == "2":
    goal = "muscle gain"
else:
    goal = "maintain fitness"

height_m = height / 100
bmi = weight / (height_m ** 2)

plan = get_workout_plan(goal, bmi)

print("\n--- ShifAI Weekly Workout Plan ---")
print("BMI:", round(bmi, 2))
print("Goal:", goal.title())

for day in plan:
    print("-", day)