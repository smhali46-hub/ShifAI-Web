from session_manager import login_user, get_current_user, logout_user
from auth_manager import register_user
import os

while True:
    user_name, user_file = get_current_user()

    print("\n==============================")
    print(f"Welcome to ShifAI, {user_name}")
    print("==============================")
    print("1. Register User")
    print("2. Login / Change User")
    print("3. Bicep Curl Counter")
    print("4. Squat Counter")
    print("5. Push-up Counter")
    print("6. Diet & BMI Coach")
    print("7. View Progress Report")
    print("8. ShifAI Chat Buddy")
    print("9. Open Dashboard")
    print("10. Logout")
    print("11. Training Guide")
    print("12. AI Workout Recommendation")
    print("13. Voice Assistant")
    print("14. Export PDF Report")
    print("15. Register Face for user login")
    print("16. Face Login")
    print("17. Admin Panel")
    print("18. AI Nutrition Analyzer")
    print("19. Set Daily Goal")
    print("20. AI Personal Trainer")
    print("21. AI Exercise Auto-Detection")
    print("22. Voice Commands")
    print("23. Food Recognition")
    print("24. ShifAI Chat Coach")
    print("25. LLM Chat Coach")
    print("26. AI Workout Plan Generator")
    print("27. User Profile Settings")
    print("28. Set Weight Goal")
    print("29. Exit")

    choice = input("Select option: ")

    if choice == "1":
        register_user()

    elif choice == "2":
        login_user()

    elif choice == "3":
        import workout_counter

    elif choice == "4":
        import squat_counter

    elif choice == "5":
        import pushup_counter

    elif choice == "6":
        import diet_coach

    elif choice == "7":
        import view_progress

    elif choice == "8":
        import chat_buddy

    elif choice == "9":
        os.system("streamlit run dashboard.py")

    elif choice == "10":
        logout_user()

    elif choice == "11":
        os.system("streamlit run training_guide.py")

    elif choice == "12":
        import workout_recommender

    elif choice == "13":
        import voice_assistant

    elif choice == "14":
        import pdf_report

    elif choice == "15":
        import register_face

    elif choice == "16":
        import face_login

    elif choice == "17":

        from admin_auth import admin_login
        if admin_login():
            os.system("streamlit run admin_panel.py")

    elif choice == "18":
        import nutrition_analyzer

    elif choice == "19":
        from goal_manager import set_daily_goal
        set_daily_goal()       

    elif choice == "20":
        import personal_trainer     

    elif choice == "21":
     import auto_exercise_detector

    elif choice == "22":
        import voice_commands

    elif choice == "23":
        os.system("streamlit run food_recognition.py")
    elif choice == "24":
        import chat_coach

    elif choice == "25":
        import llm_chat_coach

    elif choice == "26":
        import ai_workout_plan
    
    elif choice == "27":
        from user_profile import setup_profile
        setup_profile()

    elif choice == "28":
        from weight_goal import set_weight_goal
        set_weight_goal()

    elif choice == "29":
        print("Thank you for using ShifAI.")
        break

    else:
        print("Invalid option.")