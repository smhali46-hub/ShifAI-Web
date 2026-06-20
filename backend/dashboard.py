# ==========================
# 1. Imports
# ==========================
from achievement_engine import get_achievements
import streamlit as st
import pandas as pd
import plotly.express as px
import os
import json
from datetime import datetime, timedelta



# ==========================
# 2. Helper Functions
# ==========================
def calculate_fitness_score(df):
    total_reps = df["Reps"].sum()
    total_calories = df["Calories"].sum()
    exercise_count = df["Exercise"].nunique()
    workout_days = df["Date"].dt.date.nunique()

    consistency_score = min(workout_days * 15, 100)
    calorie_score = min(total_calories * 2, 100)
    variety_score = min(exercise_count * 30, 100)
    reps_score = min(total_reps / 2, 100)

    final_score = (
        consistency_score * 0.35
        + calorie_score * 0.25
        + variety_score * 0.20
        + reps_score * 0.20
    )

    return round(final_score, 2)


def calculate_streak(df):
    from datetime import date, timedelta

    workout_dates = df["Date"].dt.date.dropna().unique()
    workout_dates = sorted(workout_dates, reverse=True)

    today = date.today()
    streak = 0
    current_day = today

    for workout_day in workout_dates:
        if workout_day == current_day:
            streak += 1
            current_day -= timedelta(days=1)
        else:
            break

    return streak


def load_workout_data(file_name):
    try:
        df = pd.read_csv(
            file_name,
            header=None,
            names=["Date", "Exercise", "Reps", "Calories"]
        )
    except pd.errors.EmptyDataError:
        return None

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
    df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

    df = df.dropna(subset=["Date"])

    return df


# ==========================
# 3. Page Setup
# ==========================
st.set_page_config(
    page_title="ShifAI Dashboard",
    page_icon="💪",
    layout="wide"
)


# ==========================
# 4. Get Current User
# ==========================
SESSION_FILE = "current_user.txt"

if os.path.exists(SESSION_FILE):
    with open(SESSION_FILE, "r") as file:
        user_name = file.read().strip()
else:
    user_name = "Default_User"

if user_name == "":
    user_name = "Default_User"


safe_name = user_name.replace(" ", "_")

profile_file = f"users/{safe_name}_profile.json"
workout_file = f"users/{safe_name}.csv"
nutrition_file = f"users/{safe_name}_nutrition.csv"
goal_file = f"users/{safe_name}_goal.json"
session_file = f"sessions/{safe_name}_sessions.csv"



# ==========================
# 5. Dashboard Header
# ==========================
st.title("💪 ShifAI Fitness Dashboard")
st.subheader(f"Welcome back, {user_name} 👋")
st.write("AI Gym Fitness Progress Monitoring System")

st.sidebar.title("👤 Logged In User")
st.sidebar.success(user_name)

st.subheader("👤 User Profile")

if os.path.exists(profile_file):
    with open(profile_file, "r") as file:
        profile = json.load(file)

    pcol1, pcol2, pcol3, pcol4 = st.columns(4)
    pcol1.metric("Age", profile["age"])
    pcol2.metric("BMI", profile["bmi"])
    pcol3.metric("Goal", profile["goal"])
    pcol4.metric("Weight", f"{profile['weight_kg']} kg")
else:
    st.info("No profile found. Please create profile from main menu.")

# ==========================
# 6. Load Workout Data
# ==========================
if not os.path.exists(workout_file):
    st.warning("No workout progress found yet. Please complete one workout first.")
    st.info(f"Looking for file: {workout_file}")
    st.stop()

df = load_workout_data(workout_file)

if df is None or df.empty:
    st.warning("Your workout file is empty. Please complete one workout first.")
    st.stop()


# ==========================
# 7. Workout Statistics
# ==========================
total_workouts = len(df)
total_reps = int(df["Reps"].sum())
total_calories = round(df["Calories"].sum(), 2)

best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()

fitness_score = calculate_fitness_score(df)
workout_streak = calculate_streak(df)

if fitness_score >= 85:
    level = "Elite"
elif fitness_score >= 70:
    level = "Advanced"
elif fitness_score >= 40:
    level = "Intermediate"
else:
    level = "Beginner"


# ==========================
# 8. Top Metrics
# ==========================
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Workouts", total_workouts)
col2.metric("Total Reps", total_reps)
col3.metric("Best Exercise", best_exercise)
col4.metric("Workout Calories", total_calories)


# ==========================
# 9. Daily Goal Tracker
# ==========================
st.subheader("🎯 Daily Goal Tracker")

today = pd.Timestamp.today().date()
today_df = df[df["Date"].dt.date == today]

today_reps = int(today_df["Reps"].sum())
today_calories = round(today_df["Calories"].sum(), 2)

if os.path.exists(goal_file):
    with open(goal_file, "r") as file:
        goal_data = json.load(file)

    reps_goal = goal_data.get("daily_reps_goal", 100)
    calories_goal = goal_data.get("daily_calories_goal", 50)
else:
    reps_goal = 100
    calories_goal = 50

gcol1, gcol2 = st.columns(2)

gcol1.metric("Today Reps", f"{today_reps}/{reps_goal}")
gcol1.progress(min(today_reps / reps_goal, 1.0))

gcol2.metric("Today Calories", f"{today_calories}/{calories_goal}")
gcol2.progress(min(today_calories / calories_goal, 1.0))


# ==========================
# 10. Fitness Score AI
# ==========================
st.subheader("🏆 Fitness Score AI")

score_col1, score_col2 = st.columns(2)
score_col1.metric("Fitness Score", f"{fitness_score}/100")
score_col2.metric("Fitness Level", level)

st.progress(int(fitness_score))


# ==========================
# 11. Workout Streak
# ==========================
st.subheader("🔥 Workout Streak")

st.metric("Current Streak", f"{workout_streak} Days")

if workout_streak >= 7:
    st.success("Amazing! You are on a strong fitness streak.")
elif workout_streak >= 3:
    st.info("Good consistency. Keep going!")
elif workout_streak == 1:
    st.warning("You started today. Continue tomorrow!")
else:
    st.warning("No current streak. Start your workout today.")


# ==========================
# 12. Achievement Badges
# ==========================
st.subheader("🏆 Achievement Badges")

badges = get_achievements(df)

if len(badges) == 0:
    st.info("No achievements unlocked yet.")
else:
    for badge in badges:
        st.success(badge)


# ==========================
# 13. Workout History
# ==========================
st.subheader("Workout History")
st.dataframe(df, width="stretch")


# ==========================
# 14. Exercise-wise Reps Chart
# ==========================
st.subheader("Exercise-wise Total Reps")

exercise_chart = df.groupby("Exercise")["Reps"].sum().reset_index()

fig1 = px.bar(
    exercise_chart,
    x="Exercise",
    y="Reps",
    title="Total Reps by Exercise"
)

st.plotly_chart(fig1, width="stretch")


# ==========================
# 15. Daily Progress Chart
# ==========================
st.subheader("Daily Progress")

daily_chart = df.groupby(df["Date"].dt.date)["Reps"].sum().reset_index()
daily_chart.columns = ["Date", "Reps"]

fig2 = px.line(
    daily_chart,
    x="Date",
    y="Reps",
    markers=True,
    title="Daily Reps Progress"
)

st.plotly_chart(fig2, width="stretch")


# ==========================
# 16. Workout Calories Chart
# ==========================
st.subheader("Calories Burned")

calorie_chart = df.groupby("Exercise")["Calories"].sum().reset_index()

fig3 = px.pie(
    calorie_chart,
    names="Exercise",
    values="Calories",
    title="Calories Burned by Exercise"
)

st.plotly_chart(fig3, width="stretch")


# ==========================
# 17. Nutrition Summary
# ==========================
st.subheader("🍎 Nutrition Summary")

nutrition_df = None

if not os.path.exists(nutrition_file):
    st.info("No nutrition data found yet.")
else:
    try:
        nutrition_df = pd.read_csv(nutrition_file)
    except pd.errors.EmptyDataError:
        nutrition_df = None

    if nutrition_df is not None and not nutrition_df.empty:
        nutrition_df["Date"] = pd.to_datetime(nutrition_df["Date"], errors="coerce")
        nutrition_df["Calories"] = pd.to_numeric(nutrition_df["Calories"], errors="coerce").fillna(0)
        nutrition_df["Protein"] = pd.to_numeric(nutrition_df["Protein"], errors="coerce").fillna(0)
        nutrition_df["Carbs"] = pd.to_numeric(nutrition_df["Carbs"], errors="coerce").fillna(0)
        nutrition_df["Fat"] = pd.to_numeric(nutrition_df["Fat"], errors="coerce").fillna(0)

        food_calories = nutrition_df["Calories"].sum()
        workout_calories = df["Calories"].sum()
        net_calories = food_calories - workout_calories

        ncol1, ncol2, ncol3, ncol4 = st.columns(4)

        ncol1.metric("Food Calories", round(food_calories, 2))
        ncol2.metric("Protein", f"{round(nutrition_df['Protein'].sum(), 2)} g")
        ncol3.metric("Carbs", f"{round(nutrition_df['Carbs'].sum(), 2)} g")
        ncol4.metric("Fat", f"{round(nutrition_df['Fat'].sum(), 2)} g")

        st.subheader("⚖️ Calorie Balance")

        bcol1, bcol2, bcol3 = st.columns(3)

        bcol1.metric("Calories Consumed", round(food_calories, 2))
        bcol2.metric("Calories Burned", round(workout_calories, 2))
        bcol3.metric("Net Calories", round(net_calories, 2))

        if net_calories > 0:
            st.warning("You consumed more calories than you burned.")
        elif net_calories < 0:
            st.success("Great! You burned more calories than you consumed.")
        else:
            st.info("Calories consumed and burned are balanced.")

        st.subheader("Nutrition History")
        st.dataframe(nutrition_df, width="stretch")

        macro_data = pd.DataFrame({
            "Macro": ["Protein", "Carbs", "Fat"],
            "Value": [
                nutrition_df["Protein"].sum(),
                nutrition_df["Carbs"].sum(),
                nutrition_df["Fat"].sum()
            ]
        })

        fig4 = px.pie(
            macro_data,
            names="Macro",
            values="Value",
            title="Macro Nutrient Distribution"
        )

        st.plotly_chart(fig4, width="stretch")


# ==========================
# 18. Workout Session Reports
# ==========================
st.subheader("📋 Workout Session Reports")

session_df = None

if not os.path.exists(session_file):
    st.info("No auto-detection session reports found yet.")
else:
    try:
        session_df = pd.read_csv(session_file)
    except pd.errors.EmptyDataError:
        session_df = None

    if session_df is not None and not session_df.empty:
        session_df["Date"] = pd.to_datetime(session_df["Date"], errors="coerce")
        session_df["Duration Seconds"] = pd.to_numeric(
            session_df["Duration Seconds"],
            errors="coerce"
        ).fillna(0)

        session_df["Total Reps"] = pd.to_numeric(
            session_df["Total Reps"],
            errors="coerce"
        ).fillna(0)

        total_sessions = len(session_df)
        total_session_reps = int(session_df["Total Reps"].sum())
        total_duration = int(session_df["Duration Seconds"].sum())

        scol1, scol2, scol3 = st.columns(3)

        scol1.metric("Total Sessions", total_sessions)
        scol2.metric("Session Reps", total_session_reps)
        scol3.metric("Total Duration", f"{total_duration} sec")

        st.dataframe(session_df, width="stretch")

        fig5 = px.line(
            session_df,
            x="Date",
            y="Total Reps",
            markers=True,
            title="Auto-Detection Session Progress"
        )

        st.plotly_chart(fig5, width="stretch")


# ==========================
# Monthly Analytics
# ==========================
st.subheader("📈 Monthly Analytics")

df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_data = df.groupby("Month").agg({
    "Reps": "sum",
    "Calories": "sum"
}).reset_index()

mcol1, mcol2 = st.columns(2)

mcol1.metric("Best Reps Month", monthly_data.sort_values("Reps", ascending=False).iloc[0]["Month"])
mcol2.metric("Best Calories Month", monthly_data.sort_values("Calories", ascending=False).iloc[0]["Month"])

fig_month_reps = px.bar(
    monthly_data,
    x="Month",
    y="Reps",
    title="Monthly Total Reps"
)

st.plotly_chart(fig_month_reps, width="stretch")

fig_month_calories = px.line(
    monthly_data,
    x="Month",
    y="Calories",
    markers=True,
    title="Monthly Calories Burned"
)

st.plotly_chart(fig_month_calories, width="stretch")


# ==========================
# 19. Export Data to Excel
# ==========================
st.subheader("📤 Export Data")

excel_file = f"{safe_name}_ShifAI_Data.xlsx"

with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Workout Data", index=False)

    if nutrition_df is not None and not nutrition_df.empty:
        nutrition_df.to_excel(writer, sheet_name="Nutrition Data", index=False)

    if session_df is not None and not session_df.empty:
        session_df.to_excel(writer, sheet_name="Session Reports", index=False)

with open(excel_file, "rb") as file:
    st.download_button(
        label="Download Excel Report",
        data=file,
        file_name=excel_file,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# ==========================
# 20. ShifAI Chat Coach
# ==========================
st.subheader("🤖 ShifAI Chat Coach")

user_question = st.text_input("Ask ShifAI Coach")

if st.button("Ask Coach"):
    question = user_question.lower()

    if "lose weight" in question or "weight loss" in question:
        st.success(
            f"You burned {total_calories} workout calories. "
            "For weight loss, keep a calorie deficit, do regular workouts, and avoid excess sugar."
        )

    elif "muscle" in question:
        st.success(
            f"Your best exercise is {best_exercise}. "
            "For muscle gain, increase reps gradually and eat enough protein."
        )

    elif "progress" in question:
        st.success(
            f"You completed {total_reps} total reps and {total_workouts} workouts. "
            "Keep improving step by step."
        )

    elif "diet" in question or "food" in question:
        st.success(
            "Focus on protein, vegetables, fruits, water, and reduce oily or sugary foods."
        )

    elif "best exercise" in question:
        st.success(f"Your best exercise is {best_exercise}.")

    else:
        st.info(
            "Stay consistent. Train regularly, eat properly, sleep well, and track your progress."
        )

# ==========================
# AI Workout Plan
# ==========================
st.subheader("📋 AI Workout Plan")

plan_file = f"users/{safe_name}_workout_plan.txt"

if os.path.exists(plan_file):
    with open(plan_file, "r", encoding="utf-8") as file:
        workout_plan = file.read()

    st.text_area(
        "Your Saved Workout Plan",
        workout_plan,
        height=300
    )
else:
    st.info("No AI workout plan found yet. Generate one from the main menu.")
# ==========================
# Workout Plan Checklist
# ==========================
st.subheader("✅ Workout Plan Checklist")

checklist_file = f"users/{safe_name}_checklist.txt"

if os.path.exists(plan_file):
    plan_lines = [
        line.strip()
        for line in workout_plan.split("\n")
        if line.strip() != ""
    ]

    completed_items = []

    if os.path.exists(checklist_file):
        with open(checklist_file, "r", encoding="utf-8") as file:
            completed_items = file.read().splitlines()

    new_completed = []

    for index, item in enumerate(plan_lines):
        checked = item in completed_items

        if st.checkbox(item, value=checked, key=f"checklist_{index}"):
            new_completed.append(item)

    with open(checklist_file, "w", encoding="utf-8") as file:
        for item in new_completed:
            file.write(item + "\n")

    progress = len(new_completed) / len(plan_lines) if len(plan_lines) > 0 else 0

    st.metric("Plan Completion", f"{round(progress * 100, 2)}%")
    st.progress(progress)

else:
    st.info("Generate a workout plan first.")


# ==========================
# Weekly Calendar
# ==========================
st.subheader("📅 Workout Calendar")

calendar_data = []

for i in range(7):
    day = today + timedelta(days=i)

    completed = (
        day in df["Date"].dt.date.values
    )

    calendar_data.append({
        "Date": day.strftime("%Y-%m-%d"),
        "Day": day.strftime("%A"),
        "Workout Done": "✅" if completed else "❌"
    })

calendar_df = pd.DataFrame(calendar_data)

st.dataframe(calendar_df, use_container_width=True)

# ==========================
# Challenges System
# ==========================
st.subheader("🏆 ShifAI Challenges")

squat_reps = df[df["Exercise"] == "Squat"]["Reps"].sum()
pushup_reps = df[df["Exercise"] == "Push-up"]["Reps"].sum()
total_reps = df["Reps"].sum()
total_burned = df["Calories"].sum()

challenges = [
    {
        "name": "🔥 100 Squat Challenge",
        "current": squat_reps,
        "target": 100
    },
    {
        "name": "💪 50 Push-up Challenge",
        "current": pushup_reps,
        "target": 50
    },
    {
        "name": "🏋️ 500 Total Reps Challenge",
        "current": total_reps,
        "target": 500
    },
    {
        "name": "🔥 Burn 500 Calories Challenge",
        "current": total_burned,
        "target": 500
    },
    {
        "name": "📅 7 Day Streak Challenge",
        "current": workout_streak,
        "target": 7
    }
]

for challenge in challenges:
    progress = min(challenge["current"] / challenge["target"], 1.0)

    st.write(challenge["name"])
    st.progress(progress)
    st.write(f"{round(challenge['current'], 2)} / {challenge['target']}")

    if progress >= 1:
        st.success("Completed ✅")
    else:
        st.info("In Progress")

# ==========================
# BMI Category + Weight Goal
# ==========================
st.subheader("⚖️ BMI & Weight Goal")

weight_goal_file = f"users/{safe_name}_weight_goal.json"

if os.path.exists(profile_file):
    bmi = profile["bmi"]

    if bmi < 18.5:
        bmi_category = "Underweight"
    elif bmi < 25:
        bmi_category = "Normal"
    elif bmi < 30:
        bmi_category = "Overweight"
    else:
        bmi_category = "Obese"

    st.metric("BMI Category", bmi_category)

    if os.path.exists(weight_goal_file):
        with open(weight_goal_file, "r") as file:
            weight_goal = json.load(file)

        current_weight = weight_goal["current_weight"]
        target_weight = weight_goal["target_weight"]

        remaining = round(abs(current_weight - target_weight), 2)

        wcol1, wcol2, wcol3 = st.columns(3)

        wcol1.metric("Current Weight", f"{current_weight} kg")
        wcol2.metric("Target Weight", f"{target_weight} kg")
        wcol3.metric("Remaining", f"{remaining} kg")

        if current_weight > target_weight:
            progress = max(0, min((target_weight / current_weight), 1))
        else:
            progress = max(0, min((current_weight / target_weight), 1))

        st.progress(progress)
    else:
        st.info("No weight goal set yet.")
else:
    st.info("Create user profile first.")

    # ==========================
# About ShifAI
# ==========================
st.subheader("ℹ️ About ShifAI")

with st.expander("View Project Details"):
    st.write("""
    **ShifAI** is an AI-powered Gym & Fitness Assistant.

    It includes:
    - AI exercise detection
    - Squat, push-up, and bicep curl counters
    - Voice coach
    - Form correction
    - Nutrition tracking
    - Food recognition
    - User dashboard
    - Admin panel
    - Face login
    - AI chat coach
    - PDF and Excel reports
    """)

    st.write("**Technology Used:** Python, OpenCV, YOLOv8, Streamlit, Pandas, Plotly, Groq AI")


# ==========================
# System Health Check
# ==========================
st.subheader("🛠️ System Health Check")

required_items = {
    "users folder": "users",
    "faces folder": "faces",
    "sessions folder": "sessions",
    "assets folder": "assets",
    ".env file": ".env"
}

for item_name, item_path in required_items.items():
    if os.path.exists(item_path):
        st.success(f"✅ {item_name} found")
    else:
        st.error(f"❌ {item_name} missing")