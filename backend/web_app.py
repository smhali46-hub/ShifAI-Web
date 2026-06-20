import streamlit as st
import os
import json
import csv
from datetime import datetime, timedelta

import pandas as pd
import plotly.express as px
from PIL import Image
from dotenv import load_dotenv
from groq import Groq

from auth.auth_manager import (
    register_user_web,
    login_user_web,
    logout_user_auth,
    get_logged_user
)

load_dotenv()

st.set_page_config(
    page_title="ShifAI Web",
    page_icon="💪",
    layout="wide"
)

st.markdown("""
<style>
div.stButton > button {
    width: 100%;
    height: 3em;
    font-size: 18px;
    border-radius: 12px;
}
.block-container {
    padding: 1rem;
}
</style>
""", unsafe_allow_html=True)

st.title("💪 ShifAI Web - AI Gym Fitness Assistant")

user_name, user_file = get_logged_user()

if user_name:
    st.sidebar.success(f"Logged in: {user_name}")
    safe_name = user_name.replace(" ", "_")

    photo_file = f"users/{safe_name}_profile_photo.png"
    if os.path.exists(photo_file):
        st.sidebar.image(photo_file, width=120)
else:
    st.sidebar.warning("Not logged in")
    safe_name = None


category = st.sidebar.selectbox(
    "Select Category",
    [
        "Home",
        "User Management",
        "Profile",
        "Dashboard & Reports",
        "Nutrition",
        "AI Coach",
        "Workout Scheduler",
        "Workout Video Library",
        "Admin",
        "Project Info"
    ]
)


def load_workout_data(safe_name):
    workout_file = f"users/{safe_name}.csv"

    if not os.path.exists(workout_file):
        return pd.DataFrame(columns=["Date", "Exercise", "Reps", "Calories"])

    try:
        df = pd.read_csv(
            workout_file,
            header=None,
            names=["Date", "Exercise", "Reps", "Calories"]
        )
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=["Date", "Exercise", "Reps", "Calories"])

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
    df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

    return df.dropna(subset=["Date"])


def get_workout_summary(df):
    total_workouts = len(df)
    total_reps = int(df["Reps"].sum()) if not df.empty else 0
    total_calories = round(df["Calories"].sum(), 2) if not df.empty else 0

    if not df.empty:
        best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
    else:
        best_exercise = "N/A"

    return total_workouts, total_reps, total_calories, best_exercise


# ==========================
# Home
# ==========================
if category == "Home":

    st.title("💪 Welcome to ShifAI")
    st.subheader("AI Gym Fitness Assistant")

    st.write("""
    ShifAI helps users track workouts, monitor nutrition, generate AI fitness advice,
    follow workout schedules, view analytics, and manage progress from one web app.
    """)

    h1, h2, h3 = st.columns(3)

    h1.metric("AI Coach", "Enabled")
    h2.metric("Nutrition", "Active")
    h3.metric("Reports", "Ready")

    st.subheader("Main Features")

    st.write("✅ User Login & Profile")
    st.write("✅ Dashboard & Progress Reports")
    st.write("✅ Nutrition Analyzer")
    st.write("✅ AI Fitness Coach")
    st.write("✅ Workout Scheduler")
    st.write("✅ Admin Panel")

    st.info("Use the sidebar menu to navigate.")

    st.caption("ShifAI Web Edition | Developed by Mohamed Hasan")

# ==========================
# User Management
# ==========================
elif category == "User Management":

    st.subheader("👤 User Management")

    option = st.selectbox(
        "Select Option",
        ["Register User", "Login User", "Current User", "Logout"]
    )

    if option == "Register User":
        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")

        if st.button("Register"):
            success, message = register_user_web(username, password)
            st.success(message) if success else st.error(message)

    elif option == "Login User":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            success, message = login_user_web(username, password)
            st.success(message) if success else st.error(message)
            if success:
                st.rerun()

    elif option == "Current User":
        if user_name:
            st.success(f"Logged in as: {user_name}")
            st.write(f"User file: {user_file}")
        else:
            st.warning("No user logged in.")

    elif option == "Logout":
        if st.button("Logout"):
            logout_user_auth()
            st.success("Logged out successfully.")
            st.rerun()


# ==========================
# Profile
# ==========================
elif category == "Profile":

    st.subheader("👤 User Profile")

    if not user_name:
        st.error("Please login first.")

    else:
        profile_file = f"users/{safe_name}_profile.json"
        weight_goal_file = f"users/{safe_name}_weight_goal.json"
        photo_file = f"users/{safe_name}_profile_photo.png"

        age = st.number_input("Age", min_value=5, max_value=100, value=25)
        height = st.number_input("Height cm", min_value=80.0, max_value=250.0, value=170.0)
        weight = st.number_input("Weight kg", min_value=20.0, max_value=250.0, value=70.0)

        goal = st.selectbox(
            "Fitness Goal",
            ["Weight Loss", "Muscle Gain", "Maintain Fitness"]
        )

        if st.button("Save Profile"):
            bmi = round(weight / ((height / 100) ** 2), 2)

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

            st.success("Profile saved successfully.")

        if os.path.exists(profile_file):
            with open(profile_file, "r") as file:
                profile = json.load(file)

            p1, p2, p3, p4 = st.columns(4)
            p1.metric("Age", profile["age"])
            p2.metric("BMI", profile["bmi"])
            p3.metric("Goal", profile["goal"])
            p4.metric("Weight", f"{profile['weight_kg']} kg")

        st.subheader("⚖️ Weight Goal")

        current_weight = st.number_input("Current Weight kg", value=70.0)
        target_weight = st.number_input("Target Weight kg", value=65.0)

        if st.button("Save Weight Goal"):
            with open(weight_goal_file, "w") as file:
                json.dump(
                    {
                        "current_weight": current_weight,
                        "target_weight": target_weight
                    },
                    file,
                    indent=4
                )

            st.success("Weight goal saved.")

        if os.path.exists(weight_goal_file):
            with open(weight_goal_file, "r") as file:
                weight_goal = json.load(file)

            cw = weight_goal["current_weight"]
            tw = weight_goal["target_weight"]
            remaining = round(abs(cw - tw), 2)

            w1, w2, w3 = st.columns(3)
            w1.metric("Current", f"{cw} kg")
            w2.metric("Target", f"{tw} kg")
            w3.metric("Remaining", f"{remaining} kg")

        st.subheader("📸 Profile Photo")

        uploaded_photo = st.file_uploader(
            "Upload Profile Photo",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_photo:
            image = Image.open(uploaded_photo)
            image.save(photo_file)
            st.success("Profile photo saved.")

        if os.path.exists(photo_file):
            st.image(photo_file, width=250)


# ==========================
# Dashboard & Reports
# ==========================
elif category == "Dashboard & Reports":

    st.subheader("📊 Dashboard & Reports")

    if not user_name:
        st.error("Please login first.")

    else:
        df = load_workout_data(safe_name)
        total_workouts, total_reps, total_calories, best_exercise = get_workout_summary(df)

        option = st.selectbox(
            "Select Report",
            [
                "User Dashboard",
                "Progress Analytics",
                "Achievements",
                "Leaderboard",
                "Export Excel"
            ]
        )

        if option == "User Dashboard":
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Workouts", total_workouts)
            c2.metric("Reps", total_reps)
            c3.metric("Calories", total_calories)
            c4.metric("Best Exercise", best_exercise)

            st.subheader("Workout History")
            st.dataframe(df, width="stretch")

        elif option == "Progress Analytics":
            if df.empty:
                st.info("No workout data found.")
            else:
                exercise_chart = df.groupby("Exercise")["Reps"].sum().reset_index()
                fig1 = px.bar(exercise_chart, x="Exercise", y="Reps", title="Exercise-wise Reps")
                st.plotly_chart(fig1, width="stretch")

                daily_chart = df.groupby(df["Date"].dt.date)["Reps"].sum().reset_index()
                daily_chart.columns = ["Date", "Reps"]
                fig2 = px.line(daily_chart, x="Date", y="Reps", markers=True, title="Daily Progress")
                st.plotly_chart(fig2, width="stretch")

        elif option == "Achievements":
            badges = []

            if total_workouts >= 1:
                badges.append("🏅 First Workout")
            if total_reps >= 100:
                badges.append("💪 100 Reps Club")
            if total_reps >= 500:
                badges.append("🔥 500 Reps Master")
            if total_calories >= 100:
                badges.append("🍎 Calorie Burner")

            if badges:
                for badge in badges:
                    st.success(badge)
            else:
                st.info("No achievements yet.")

        elif option == "Leaderboard":
            user_files = [
                f for f in os.listdir("users")
                if f.endswith(".csv") and "_nutrition" not in f
            ]

            data = []

            for file in user_files:
                name = file.replace(".csv", "").replace("_", " ")
                temp_safe = file.replace(".csv", "")
                temp_df = load_workout_data(temp_safe)
                _, reps, calories, _ = get_workout_summary(temp_df)

                data.append({
                    "User": name,
                    "Total Reps": reps,
                    "Calories": calories
                })

            leaderboard_df = pd.DataFrame(data)

            if leaderboard_df.empty:
                st.info("No leaderboard data.")
            else:
                leaderboard_df = leaderboard_df.sort_values("Total Reps", ascending=False).reset_index(drop=True)
                leaderboard_df.insert(0, "Rank", leaderboard_df.index + 1)
                st.dataframe(leaderboard_df, width="stretch")

        elif option == "Export Excel":
            excel_file = f"{safe_name}_ShifAI_Web_Report.xlsx"

            with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
                df.to_excel(writer, sheet_name="Workout Data", index=False)

            with open(excel_file, "rb") as file:
                st.download_button(
                    "Download Excel Report",
                    data=file,
                    file_name=excel_file,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )


# ==========================
# Nutrition
# ==========================
elif category == "Nutrition":

    st.subheader("🍎 Nutrition Center")

    if not user_name:
        st.error("Please login first.")

    else:
        nutrition_file = f"users/{safe_name}_nutrition.csv"

        option = st.selectbox(
            "Select Nutrition Option",
            ["Nutrition Analyzer", "Food Image Upload"]
        )

        food_db = {
            "apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0},
            "banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0},
            "biryani": {"calories": 450, "protein": 25, "carbs": 55, "fat": 15},
            "rice": {"calories": 200, "protein": 4, "carbs": 45, "fat": 1},
            "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
            "egg": {"calories": 78, "protein": 6, "carbs": 1, "fat": 5},
            "milk": {"calories": 150, "protein": 8, "carbs": 12, "fat": 8},
            "oats": {"calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        }

        if option == "Nutrition Analyzer":
            food_text = st.text_input("Enter food items", "egg banana milk")

            if st.button("Analyze"):
                total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}
                found = []

                for food, values in food_db.items():
                    if food in food_text.lower():
                        found.append(food)
                        for key in total:
                            total[key] += values[key]

                if not found:
                    st.warning("Food not found.")
                else:
                    st.success("Detected: " + ", ".join(found))

                    n1, n2, n3, n4 = st.columns(4)
                    n1.metric("Calories", total["calories"])
                    n2.metric("Protein", f"{total['protein']} g")
                    n3.metric("Carbs", f"{total['carbs']} g")
                    n4.metric("Fat", f"{total['fat']} g")

                    if st.button("Save Nutrition"):
                        file_exists = os.path.exists(nutrition_file)

                        with open(nutrition_file, "a", newline="") as file:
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

                        st.success("Nutrition saved.")

        elif option == "Food Image Upload":
            st.info("This web version uses manual food selection after image upload.")

            uploaded_file = st.file_uploader("Upload food image", type=["jpg", "jpeg", "png"])

            if uploaded_file:
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Food Image", width="stretch")

                food_name = st.selectbox("Select food manually", list(food_db.keys()))
                food = food_db[food_name]

                f1, f2, f3, f4 = st.columns(4)
                f1.metric("Calories", food["calories"])
                f2.metric("Protein", f"{food['protein']} g")
                f3.metric("Carbs", f"{food['carbs']} g")
                f4.metric("Fat", f"{food['fat']} g")


# ==========================
# AI Coach
# ==========================
elif category == "AI Coach":

    st.subheader("🤖 AI Coach")

    if not user_name:
        st.error("Please login first.")

    else:
        df = load_workout_data(safe_name)
        _, total_reps, total_calories, best_exercise = get_workout_summary(df)

        option = st.selectbox(
            "Select AI Coach",
            ["Basic Coach", "LLM Coach", "AI Fitness Insights"]
        )

        if option == "Basic Coach":
            question = st.text_area("Ask ShifAI")

            if st.button("Ask"):
                st.info(
                    f"""
                    Total Reps: {total_reps}
                    Calories Burned: {total_calories}
                    Best Exercise: {best_exercise}

                    Advice:
                    Train consistently, increase reps slowly, eat enough protein, and track progress weekly.
                    """
                )

        elif option == "LLM Coach":
            groq_api_key = os.getenv("GROQ_API_KEY")

            if not groq_api_key:
                st.error("GROQ_API_KEY missing in .env.")
            else:
                question = st.text_area("Ask AI Coach")

                if st.button("Ask AI"):
                    client = Groq(api_key=groq_api_key)

                    response = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are ShifAI, a safe and practical AI fitness coach."
                            },
                            {
                                "role": "user",
                                "content": f"""
                                User: {user_name}
                                Total Reps: {total_reps}
                                Calories Burned: {total_calories}
                                Best Exercise: {best_exercise}

                                Question: {question}
                                """
                            }
                        ]
                    )

                    st.success(response.choices[0].message.content)

        elif option == "AI Fitness Insights":
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Reps", total_reps)
            c2.metric("Calories", total_calories)
            c3.metric("Best Exercise", best_exercise)

            if total_reps < 100:
                st.warning("Beginner stage. Focus on consistency.")
            elif total_reps < 500:
                st.info("Good progress. Increase reps slowly.")
            else:
                st.success("Excellent consistency.")


# ==========================
# Workout Scheduler
# ==========================
elif category == "Workout Scheduler":

    st.subheader("📅 Workout Scheduler")

    if not user_name:
        st.error("Please login first.")

    else:
        schedule_file = f"users/{safe_name}_schedule.json"

        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        exercises = ["Rest", "Squat", "Push-up", "Bicep Curl", "Walking", "Stretching"]

        schedule = {}

        for day in days:
            schedule[day] = st.selectbox(day, exercises, key=f"schedule_{day}")

        if st.button("Save Schedule"):
            with open(schedule_file, "w") as file:
                json.dump(schedule, file, indent=4)

            st.success("Schedule saved.")

        if os.path.exists(schedule_file):
            with open(schedule_file, "r") as file:
                saved_schedule = json.load(file)

            st.dataframe(pd.DataFrame(saved_schedule.items(), columns=["Day", "Workout"]), width="stretch")


# ==========================
# Workout Video Library
# ==========================
elif category == "Workout Video Library":

    st.subheader("🎥 Workout Video Library")

    video_option = st.selectbox(
        "Select Exercise Video",
        ["Squat", "Push-up", "Bicep Curl"]
    )

    video_files = {
        "Squat": "assets/videos/squat.mp4",
        "Push-up": "assets/videos/pushup.mp4",
        "Bicep Curl": "assets/videos/bicep_curl.mp4"
    }

    video_path = video_files[video_option]

    if os.path.exists(video_path):
        with open(video_path, "rb") as file:
            st.video(file.read())
    else:
        st.warning(f"Video not found: {video_path}")


# ==========================
# Admin
# ==========================
elif category == "Admin":

    st.subheader("🛠️ Admin Panel")

    admin_user = st.text_input("Admin Username")
    admin_pass = st.text_input("Admin Password", type="password")

    if st.button("Admin Login"):
        if admin_user == "admin" and admin_pass == "ShifAI@2026":
            st.session_state.admin_logged_in = True
            st.success("Admin login successful.")
        else:
            st.error("Invalid credentials.")

    if st.session_state.get("admin_logged_in", False):
        user_files = [
            f for f in os.listdir("users")
            if f.endswith(".csv") and "_nutrition" not in f
        ]

        data = []

        for file in user_files:
            name = file.replace(".csv", "").replace("_", " ")
            temp_safe = file.replace(".csv", "")
            temp_df = load_workout_data(temp_safe)
            workouts, reps, calories, best = get_workout_summary(temp_df)

            data.append({
                "User": name,
                "Workouts": workouts,
                "Reps": reps,
                "Calories": calories,
                "Best Exercise": best
            })

        admin_df = pd.DataFrame(data)

        st.dataframe(admin_df, width="stretch")


# ==========================
# Project Info
# ==========================
elif category == "Project Info":

    st.subheader("ℹ️ About ShifAI")

    st.write("""
    **ShifAI Web Edition** is the cloud/mobile-friendly version of ShifAI.

    This version supports:

    - User login
    - Profile management
    - Dashboard
    - Nutrition
    - AI Coach
    - Workout scheduler
    - Video library
    - Admin panel

    Desktop-only features such as webcam workout detection, face login, and voice commands are kept in `main_app.py`.
    """)