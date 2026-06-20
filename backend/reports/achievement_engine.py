def get_achievements(df):

    badges = []

    total_reps = df["Reps"].sum()
    total_calories = df["Calories"].sum()
    workout_count = len(df)

    if workout_count >= 1:
        badges.append("🏅 First Workout")

    if total_reps >= 100:
        badges.append("💪 100 Reps Club")

    if total_reps >= 500:
        badges.append("🔥 500 Reps Master")

    if total_calories >= 100:
        badges.append("🍎 Calorie Burner")

    if total_calories >= 500:
        badges.append("🚀 Fat Loss Champion")

    if "Squat" in df["Exercise"].values:
        badges.append("🏋️ Squat Warrior")

    if "Push-up" in df["Exercise"].values:
        badges.append("💥 Push-up Master")

    if "Bicep Curl" in df["Exercise"].values:
        badges.append("💪 Arm Builder")

    return badges