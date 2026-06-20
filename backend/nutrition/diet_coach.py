def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / (height_m ** 2)

print("Welcome to ShifAI Diet Coach")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter height in cm: "))
weight = float(input("Enter weight in kg: "))

print("\nChoose goal:")
print("1. Weight Loss")
print("2. Muscle Gain")
print("3. Maintain Fitness")

choice = input("Select goal: ")

bmi = calculate_bmi(weight, height)

if choice == "1":
    goal = "Weight Loss"
    diet = [
        "Breakfast: Oats + banana",
        "Lunch: Grilled chicken/fish + vegetables",
        "Snack: Apple or nuts",
        "Dinner: Salad + boiled eggs"
    ]
elif choice == "2":
    goal = "Muscle Gain"
    diet = [
        "Breakfast: Eggs + brown bread",
        "Lunch: Rice + chicken/fish",
        "Snack: Protein shake or nuts",
        "Dinner: Sweet potato + paneer/chicken"
    ]
else:
    goal = "Maintain Fitness"
    diet = [
        "Breakfast: Balanced breakfast",
        "Lunch: Rice/chapati + protein",
        "Snack: Fruits",
        "Dinner: Light vegetables + protein"
    ]

print("\n--- ShifAI Diet Report ---")
print("Name:", name)
print("Age:", age)
print("BMI:", round(bmi, 2))
print("Goal:", goal)

print("\nDiet Plan:")
for item in diet:
    print("-", item)