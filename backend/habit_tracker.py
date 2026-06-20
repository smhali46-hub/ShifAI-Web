def habit_message(workouts_per_week, missed_days):
    if missed_days >= 3:
        return {
            "status": "High Risk",
            "message": "You are missing many workouts. ShifAI suggests a lighter workout plan."
        }
    elif missed_days == 1 or missed_days == 2:
        return {
            "status": "Medium Risk",
            "message": "You missed some workouts. Try a short 20-minute session today."
        }
    else:
        return {
            "status": "Good",
            "message": "Excellent! You are maintaining your fitness habit."
        }