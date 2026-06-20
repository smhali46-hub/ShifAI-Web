import streamlit as st
import subprocess
import os

from auth.auth_manager import (
    register_user_web,
    login_user_web,
    logout_user_auth,
    get_logged_user
)

st.set_page_config(
    page_title="ShifAI Web App",
    page_icon="💪",
    layout="wide"
)

st.title("💪 ShifAI - AI Gym Fitness Assistant")

user_name, user_file = get_logged_user()

if user_name:
    st.sidebar.success(f"Logged in: {user_name}")
else:
    st.sidebar.warning("Not logged in")

if user_name:
    safe_name = user_name.replace(" ", "_")
    sidebar_photo = f"users/{safe_name}_profile_photo.png"

    if os.path.exists(sidebar_photo):
        st.sidebar.image(sidebar_photo, caption=user_name, width=120)


def run_command(command):
    subprocess.Popen(command, shell=True)


category = st.sidebar.selectbox(
    "Select Category",
    [
        "User Management",
        "Profile & Settings",
        "Workout Training",
        "Workout Video Library",
        "Nutrition",
        "AI Coach",
        "Dashboard & Reports",
        "Workout Scheduler",
        "Admin",
        "Project Info"
    ]
)

# ==========================
# User Management
# ==========================
if category == "User Management":

    option = st.selectbox(
        "Select Option",
        [
            "Register User",
            "Login User",
            "Current User",
            "Logout"
        ]
    )

    if option == "Register User":
        st.subheader("Register New User")

        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")

        if st.button("Register"):
            success, message = register_user_web(username, password)
            if success:
                st.success(message)
            else:
                st.error(message)

    elif option == "Login User":
        st.subheader("Login User")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            success, message = login_user_web(username, password)
            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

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
elif category == "Profile & Settings":

    st.subheader("👤 User Profile")

    if not user_name:
        st.error("Please login first.")

    else:
        import json
        import os

        safe_name = user_name.replace(" ", "_")
        profile_file = f"users/{safe_name}_profile.json"

        age = st.number_input("Age", min_value=5, max_value=100, value=25)
        height = st.number_input("Height cm", min_value=80.0, max_value=250.0, value=170.0)
        weight = st.number_input("Weight kg", min_value=20.0, max_value=250.0, value=70.0)

        goal = st.selectbox(
            "Fitness Goal",
            ["Weight Loss", "Muscle Gain", "Maintain Fitness"]
        )

        if st.button("Save Profile"):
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

            st.success("Profile saved successfully.")

        if os.path.exists(profile_file):
            with open(profile_file, "r") as file:
                profile = json.load(file)

            st.subheader("Saved Profile")

            p1, p2, p3, p4 = st.columns(4)
            p1.metric("Age", profile["age"])
            p2.metric("BMI", profile["bmi"])
            p3.metric("Goal", profile["goal"])
            p4.metric("Weight", f"{profile['weight_kg']} kg")
    
    # ==========================
    # Weight Goal Tracker
    # ==========================
    st.subheader("⚖️ Weight Goal Tracker")

    weight_goal_file = f"users/{safe_name}_weight_goal.json"

    current_weight = st.number_input(
        "Current Weight kg",
        min_value=20.0,
        max_value=250.0,
        value=70.0,
        key="current_weight_goal"
    )

    target_weight = st.number_input(
        "Target Weight kg",
        min_value=20.0,
        max_value=250.0,
        value=65.0,
        key="target_weight_goal"
    )

    if st.button("Save Weight Goal"):
        weight_goal = {
            "current_weight": current_weight,
            "target_weight": target_weight
        }

        with open(weight_goal_file, "w") as file:
            json.dump(weight_goal, file, indent=4)

        st.success("Weight goal saved successfully.")

    if os.path.exists(weight_goal_file):
        with open(weight_goal_file, "r") as file:
            weight_goal = json.load(file)

        cw = weight_goal["current_weight"]
        tw = weight_goal["target_weight"]

        remaining = round(abs(cw - tw), 2)

        w1, w2, w3 = st.columns(3)

        w1.metric("Current Weight", f"{cw} kg")
        w2.metric("Target Weight", f"{tw} kg")
        w3.metric("Remaining", f"{remaining} kg")

        if cw > tw:
            progress = max(0, min(tw / cw, 1))
            st.info("Goal: Weight Loss")
        elif cw < tw:
            progress = max(0, min(cw / tw, 1))
            st.info("Goal: Weight Gain")
        else:
            progress = 1
            st.success("Target weight achieved!")

        st.progress(progress)

    # ==========================
    # Profile Photo Upload
    # ==========================
    st.subheader("📸 Profile Photo")

    from PIL import Image

    profile_photo_file = f"users/{safe_name}_profile_photo.png"

    uploaded_photo = st.file_uploader(
        "Upload Profile Photo",
        type=["jpg", "jpeg", "png"],
        key="profile_photo_upload"
    )

    if uploaded_photo:
        image = Image.open(uploaded_photo)
        image.save(profile_photo_file)

        st.success("Profile photo saved successfully.")

    if os.path.exists(profile_photo_file):
        st.image(
            profile_photo_file,
            caption=f"{user_name}'s Profile Photo",
            width=250
        )
    else:
        st.info("No profile photo uploaded yet.")

# ==========================
# Workout Training
# ==========================
elif category == "Workout Training":

    st.subheader("Workout Training")

    option = st.selectbox(
        "Select Workout",
        [
            "Squat Counter",
            "Push-up Counter",
            "Bicep Curl Counter",
            "AI Auto Exercise Detection",
            "Training Guide"
        ]
    )

    # ---------- Training Guide ----------
    if option == "Training Guide":

        st.subheader("🏋️ ShifAI Training Guide")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("🏋️ Squat Guide"):
                st.session_state.selected_guide = "Squat"

        with col2:
            if st.button("💪 Push-up Guide"):
                st.session_state.selected_guide = "Push-up"

        with col3:
            if st.button("🏋️ Bicep Curl Guide"):
                st.session_state.selected_guide = "Bicep Curl"

        if "selected_guide" not in st.session_state:
            st.session_state.selected_guide = "Squat"

        guide_data = {
            "Squat": {
                "title": "✅ Correct Squat Form",
                "image": "assets/squat_guide.png",
                "steps": [
                    "Stand with feet shoulder-width apart.",
                    "Keep your back straight.",
                    "Bend knees and lower hips.",
                    "Keep knees aligned with toes.",
                    "Push through heels to stand up."
                ]
            },
            "Push-up": {
                "title": "✅ Correct Push-up Form",
                "image": "assets/pushup_guide.png",
                "steps": [
                    "Keep body straight from head to heels.",
                    "Keep hands slightly wider than shoulders.",
                    "Lower chest near the floor.",
                    "Push back up with control."
                ]
            },
            "Bicep Curl": {
                "title": "✅ Correct Bicep Curl Form",
                "image": "assets/bicep_guide.png",
                "steps": [
                    "Stand straight.",
                    "Keep elbows close to your body.",
                    "Curl slowly upward.",
                    "Lower slowly with control."
                ]
            }
        }

        selected_name = st.session_state.selected_guide
        selected = guide_data[selected_name]

        st.header(selected["title"])

        if os.path.exists(selected["image"]):
            st.image(
                selected["image"],
                caption=selected_name,
                width="stretch"
            )
        else:
            st.error(f"Image not found: {selected['image']}")

        st.subheader("Steps")
        for step in selected["steps"]:
            st.write("✅", step)

    # ---------- Workout Counters ----------
    else:
        if not user_name:
            st.error("Please login first.")

        target_reps = st.number_input(
            "Target Reps",
            min_value=1,
            value=10,
            step=1
        )

        target_time = st.number_input(
            "Target Time Seconds",
            min_value=10,
            value=60,
            step=10
        )

        if st.button("Start"):

            if not user_name:
                st.error("Please login first.")

            elif option == "Squat Counter":
                run_command(
                    f"python -m workout.squat_counter {target_reps} {target_time}"
                )

            elif option == "Push-up Counter":
                run_command(
                    f"python -m workout.pushup_counter {target_reps} {target_time}"
                )

            elif option == "Bicep Curl Counter":
                run_command(
                    f"python -m workout.workout_counter {target_reps} {target_time}"
                )

            elif option == "AI Auto Exercise Detection":
                run_command(
                    "python -m workout.auto_exercise_detector"
                )

# ==========================
# Workout Video Library
# ==========================
elif category == "Workout Video Library":

    st.subheader("🎥 Workout Video Library")

    video_option = st.selectbox(
        "Select Exercise Video",
        [
            "Squat",
            "Push-up",
            "Bicep Curl"
        ]
    )

    video_files = {
        "Squat": "assets/videos/squat.mp4",
        "Push-up": "assets/videos/pushup.mp4",
        "Bicep Curl": "assets/videos/bicep_curl.mp4"
    }

    selected_video = video_files[video_option]

    st.write(f"### {video_option} Tutorial")

    if os.path.exists(selected_video):
        video_file = open(selected_video, "rb")
        video_bytes = video_file.read()
        st.video(video_bytes)
    else:
        st.warning(f"Video not found: {selected_video}")
        st.info("Please add the video file in assets/videos folder.")
    notes = {
        "Squat": [
            "Keep feet shoulder-width apart.",
            "Keep your back straight.",
            "Lower hips slowly.",
            "Do not let knees collapse inward."
        ],
        "Push-up": [
            "Keep body straight.",
            "Lower chest near floor.",
            "Do not drop hips.",
            "Push up with control."
        ],
        "Bicep Curl": [
            "Keep elbows close.",
            "Do not swing body.",
            "Curl slowly.",
            "Lower with control."
        ]
    }

    st.subheader("Training Notes")
    for note in notes[video_option]:
        st.write("✅", note)

# ==========================
# Nutrition
# ==========================
elif category == "Nutrition":

    st.subheader("🍎 Nutrition Center")

    option = st.selectbox(
        "Select Nutrition Option",
        [
            "Diet & BMI Coach",
            "Nutrition Analyzer",
            "Food Recognition"
        ]
    )

    if not user_name:
        st.error("Please login first.")

    else:
        safe_name = user_name.replace(" ", "_")
        nutrition_file = f"users/{safe_name}_nutrition.csv"

        # --------------------------
        # Diet & BMI Coach
        # --------------------------
        if option == "Diet & BMI Coach":
            st.subheader("🥗 Diet & BMI Coach")

            age = st.number_input("Age", min_value=5, max_value=100, value=25)
            height = st.number_input("Height in cm", min_value=80.0, max_value=250.0, value=170.0)
            weight = st.number_input("Weight in kg", min_value=20.0, max_value=250.0, value=70.0)

            goal = st.selectbox(
                "Fitness Goal",
                ["Weight Loss", "Muscle Gain", "Maintain Fitness"]
            )

            if st.button("Generate Diet Plan"):
                height_m = height / 100
                bmi = round(weight / (height_m ** 2), 2)

                st.metric("BMI", bmi)

                if goal == "Weight Loss":
                    diet = [
                        "Breakfast: Oats + banana",
                        "Lunch: Grilled chicken/fish + vegetables",
                        "Snack: Apple or nuts",
                        "Dinner: Salad + boiled eggs"
                    ]
                elif goal == "Muscle Gain":
                    diet = [
                        "Breakfast: Eggs + brown bread",
                        "Lunch: Rice + chicken/fish",
                        "Snack: Protein shake or nuts",
                        "Dinner: Sweet potato + chicken/paneer"
                    ]
                else:
                    diet = [
                        "Breakfast: Balanced breakfast",
                        "Lunch: Rice/chapati + protein",
                        "Snack: Fruits",
                        "Dinner: Light vegetables + protein"
                    ]

                st.subheader("Recommended Diet Plan")
                for item in diet:
                    st.write("✅", item)

        # --------------------------
        # Nutrition Analyzer
        # --------------------------
        elif option == "Nutrition Analyzer":
            st.subheader("🍽️ Nutrition Analyzer")

            food_db = {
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

            food_text = st.text_input("Enter food items", "egg banana milk")

            if st.button("Analyze Food"):
                total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}
                found_items = []

                for food, values in food_db.items():
                    if food in food_text.lower():
                        found_items.append(food)
                        for key in total:
                            total[key] += values[key]

                if not found_items:
                    st.warning("Food not found in database.")
                else:
                    st.success("Detected: " + ", ".join(found_items))

                    c1, c2, c3, c4 = st.columns(4)
                    c1.metric("Calories", total["calories"])
                    c2.metric("Protein", f"{total['protein']} g")
                    c3.metric("Carbs", f"{total['carbs']} g")
                    c4.metric("Fat", f"{total['fat']} g")

                    if st.button("Save Nutrition"):
                        import csv
                        from datetime import datetime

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

                        st.success("Nutrition saved successfully.")

        # --------------------------
        # Food Recognition
        # --------------------------
        elif option == "Food Recognition":
            st.subheader("📷 Food Recognition")
            st.info("This version does not auto-detect food. Please upload the image and select the correct food manually.")

            from PIL import Image
            import csv
            from datetime import datetime

            food_db = {
                "biryani": {"calories": 450, "protein": 25, "carbs": 55, "fat": 15},
                "rice": {"calories": 200, "protein": 4, "carbs": 45, "fat": 1},
                "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
                "egg": {"calories": 78, "protein": 6, "carbs": 1, "fat": 5},
                "banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0},
                "apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0},
                "milk": {"calories": 150, "protein": 8, "carbs": 12, "fat": 8},
                "oats": {"calories": 150, "protein": 5, "carbs": 27, "fat": 3},
            }

            uploaded_file = st.file_uploader(
                "Upload food image",
                type=["jpg", "jpeg", "png"]
            )

            if uploaded_file:
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Food Image", width="stretch")

                food_name = st.selectbox(
                    "Select detected food",
                    list(food_db.keys())
                )

                food = food_db[food_name]

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Calories", food["calories"])
                c2.metric("Protein", f"{food['protein']} g")
                c3.metric("Carbs", f"{food['carbs']} g")
                c4.metric("Fat", f"{food['fat']} g")

                if st.button("Save Food Nutrition"):
                    file_exists = os.path.exists(nutrition_file)

                    with open(nutrition_file, "a", newline="") as file:
                        writer = csv.writer(file)

                        if not file_exists:
                            writer.writerow(["Date", "Food", "Calories", "Protein", "Carbs", "Fat"])

                        writer.writerow([
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            food_name,
                            food["calories"],
                            food["protein"],
                            food["carbs"],
                            food["fat"]
                        ])

                    st.success("Food nutrition saved successfully.")


# ==========================
# AI Coach
# ==========================
elif category == "AI Coach":

    st.subheader("🤖 AI Coach Center")

    option = st.selectbox(
        "Select AI Coach",
        [
            "AI Fitness Insights",
            "Basic Chat Coach",
            "LLM Chat Coach",
            "AI Workout Plan Generator",
            "AI Personal Trainer"
        ]
    )

    if not user_name:
        st.error("Please login first.")

    else:
        import pandas as pd
        from groq import Groq
        from dotenv import load_dotenv
        import os

        load_dotenv()

        safe_name = user_name.replace(" ", "_")
        workout_file = f"users/{safe_name}.csv"
        plan_file = f"users/{safe_name}_workout_plan.txt"

        total_reps = 0
        total_calories = 0
        best_exercise = "N/A"

        if os.path.exists(workout_file):
            try:
                df = pd.read_csv(
                    workout_file,
                    header=None,
                    names=["Date", "Exercise", "Reps", "Calories"]
                )

                df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
                df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

                total_reps = int(df["Reps"].sum())
                total_calories = round(df["Calories"].sum(), 2)

                if len(df) > 0:
                    best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()

            except:
                pass



         # --------------------------
        # AI Fitness Insights
        # --------------------------
        if option == "AI Fitness Insights":

            st.subheader("🧠 AI Fitness Insights")

            st.write(f"Hello **{user_name}**, here is your current fitness analysis:")

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Reps", total_reps)
            c2.metric("Calories Burned", total_calories)
            c3.metric("Best Exercise", best_exercise)

            st.subheader("Insights")

            if total_reps < 100:
                st.warning("You are still in the beginner stage. Focus on consistency.")
            elif total_reps < 500:
                st.info("Good progress. Increase your reps slowly each week.")
            else:
                st.success("Excellent consistency. You can try advanced targets.")

            if total_calories < 100:
                st.info("Add more calorie-burning exercises like squats and walking.")
            else:
                st.success("Your calorie burn is improving well.")

            if best_exercise == "Squat":
                st.success("Your lower-body training is strong.")
            elif best_exercise == "Push-up":
                st.success("Your upper-body strength is improving.")
            elif best_exercise == "Bicep Curl":
                st.success("Your arm training is your strongest area.")

            st.subheader("Recommended Next Goal")

            next_reps_goal = total_reps + 100
            next_calorie_goal = total_calories + 50

            st.write(f"🎯 Next reps goal: **{next_reps_goal} reps**")
            st.write(f"🔥 Next calories goal: **{next_calorie_goal} calories**")

        # --------------------------
        # Basic Chat Coach
        # --------------------------
        elif option == "Basic Chat Coach":

            st.subheader("💬 Basic ShifAI Coach")

            question = st.text_area("Ask ShifAI Coach")

            if st.button("Ask"):

                if question.strip() == "":
                    st.warning("Please type a question.")

                else:
                    st.info(
                        f"""
                        Based on your progress:

                        Total Reps: {total_reps}
                        Calories Burned: {total_calories}
                        Best Exercise: {best_exercise}

                        My advice:
                        - Train at least 3 to 5 days per week.
                        - Increase reps slowly.
                        - Eat enough protein.
                        - Drink enough water.
                        - Track your progress in the dashboard.

                        For more personalized answers, use **LLM Chat Coach**.
                        """
            )
        # --------------------------
        # LLM Chat Coach
        # --------------------------
        elif option == "LLM Chat Coach":

            st.subheader("🧠 LLM ShifAI Chat Coach")

            groq_api_key = os.getenv("GROQ_API_KEY")

            if not groq_api_key:
                st.error("GROQ_API_KEY not found in .env file.")
            else:
                user_question = st.text_area("Ask your AI fitness coach")

                if st.button("Ask AI Coach"):

                    client = Groq(api_key=groq_api_key)

                    summary = f"""
                    User: {user_name}
                    Total Reps: {total_reps}
                    Workout Calories Burned: {total_calories}
                    Best Exercise: {best_exercise}
                    """

                    response = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are ShifAI, a helpful AI fitness coach. "
                                    "Give safe, practical, beginner-friendly advice. "
                                    "Do not give medical diagnosis."
                                )
                            },
                            {
                                "role": "user",
                                "content": f"Workout history:\n{summary}\n\nQuestion:\n{user_question}"
                            }
                        ]
                    )

                    st.success(response.choices[0].message.content)

        # --------------------------
        # AI Workout Plan Generator
        # --------------------------
        elif option == "AI Workout Plan Generator":

            st.subheader("📋 AI Workout Plan Generator")

            goal = st.selectbox(
                "Goal",
                ["Weight Loss", "Muscle Gain", "Maintain Fitness"]
            )

            level = st.selectbox(
                "Fitness Level",
                ["Beginner", "Intermediate", "Advanced"]
            )

            days = st.number_input(
                "Days per week",
                min_value=1,
                max_value=7,
                value=4
            )

            if st.button("Generate Workout Plan"):

                groq_api_key = os.getenv("GROQ_API_KEY")

                if not groq_api_key:
                    st.error("GROQ_API_KEY not found in .env file.")
                else:
                    client = Groq(api_key=groq_api_key)

                    prompt = f"""
                    Create a safe weekly workout plan for this user.

                    User: {user_name}
                    Total Reps: {total_reps}
                    Workout Calories Burned: {total_calories}
                    Best Exercise: {best_exercise}

                    Goal: {goal}
                    Level: {level}
                    Days per week: {days}

                    Use simple exercises:
                    - Squat
                    - Push-up
                    - Bicep Curl
                    - Walking
                    - Stretching
                    - Rest

                    Give day-wise plan with sets, reps, and short tips.
                    """

                    response = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are ShifAI, a safe AI fitness coach."
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    )

                    plan = response.choices[0].message.content

                    with open(plan_file, "w", encoding="utf-8") as file:
                        file.write(plan)

                    st.success("Workout plan generated and saved.")
                    st.text_area("Your AI Workout Plan", plan, height=300)

            if os.path.exists(plan_file):
                with open(plan_file, "r", encoding="utf-8") as file:
                    saved_plan = file.read()

                st.subheader("Saved Workout Plan")
                st.text_area("Saved Plan", saved_plan, height=250)

        # --------------------------
        # AI Personal Trainer
        # --------------------------
        elif option == "AI Personal Trainer":

            st.subheader("🏋️ AI Personal Trainer Advice")

            st.write(f"Total Reps: **{total_reps}**")
            st.write(f"Workout Calories Burned: **{total_calories}**")
            st.write(f"Best Exercise: **{best_exercise}**")

            if total_reps < 100:
                st.warning("Focus on consistency. Try to reach 100 total reps.")
            elif total_reps < 500:
                st.info("Good progress. Increase your daily target slowly.")
            else:
                st.success("Excellent performance. You can add advanced workouts.")

            if total_calories < 50:
                st.info("Tip: Add more squats, push-ups, or walking to burn more calories.")
            else:
                st.success("Your calorie burn is improving. Keep going!")

# ==========================
# Dashboard & Reports
# ==========================
elif category == "Dashboard & Reports":

    st.subheader("📊 Dashboard & Reports")

    if not user_name:
        st.error("Please login first.")

    else:
        import pandas as pd
        import plotly.express as px
        import os
        from datetime import date

        safe_name = user_name.replace(" ", "_")
        workout_file = f"users/{safe_name}.csv"
        nutrition_file = f"users/{safe_name}_nutrition.csv"

        report_option = st.selectbox(
            "Select Report",
            [
                "User Dashboard",
                "Progress Analytics",
                "Achievements",
                "Leaderboard",
                "Export PDF",
                "Export Excel"
            ]
        )

        if not os.path.exists(workout_file):
            st.warning("No workout data found yet.")
        else:
            df = pd.read_csv(
                workout_file,
                header=None,
                names=["Date", "Exercise", "Reps", "Calories"]
            )

            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
            df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
            df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

            total_workouts = len(df)
            total_reps = int(df["Reps"].sum())
            total_calories = round(df["Calories"].sum(), 2)

            if total_workouts > 0:
                best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
            else:
                best_exercise = "N/A"

            # ==========================
            # User Dashboard
            # ==========================
            if report_option == "User Dashboard":

                st.subheader("👤 User Dashboard")

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("Total Workouts", total_workouts)
                c2.metric("Total Reps", total_reps)
                c3.metric("Calories Burned", total_calories)
                c4.metric("Best Exercise", best_exercise)

                st.subheader("Workout History")
                st.dataframe(df, width="stretch")

               
                # ==========================
                # Fitness Level + Rewards
                # ==========================
                st.subheader("🎖️ Fitness Level & Rewards")

                reward_points = total_reps + int(total_calories)

                if total_reps < 100:
                    fitness_level = "🥉 Beginner"
                    next_target = 100
                    progress_to_next = total_reps / 100

                elif total_reps < 500:
                    fitness_level = "🥈 Intermediate"
                    next_target = 500
                    progress_to_next = (total_reps - 100) / 400

                elif total_reps < 1000:
                    fitness_level = "🥇 Advanced"
                    next_target = 1000
                    progress_to_next = (total_reps - 500) / 500

                else:
                    fitness_level = "🔥 Elite"
                    next_target = total_reps
                    progress_to_next = 1

                rcol1, rcol2, rcol3 = st.columns(3)

                rcol1.metric("Current Level", fitness_level)
                rcol2.metric("Reward Points", reward_points)
                rcol3.metric("Next Target", f"{next_target} reps")

                st.progress(progress_to_next)

                if fitness_level == "🔥 Elite":
                    st.success("You reached Elite level!")
                else:
                    st.info(f"Keep going! Reach {next_target} reps for next level.")

                st.subheader("🏅 Badge Collection")

                badges = []

                if total_reps >= 100:
                    badges.append("💪 100 Reps Club")

                if total_reps >= 500:
                    badges.append("🔥 Fitness Warrior")

                if total_reps >= 1000:
                    badges.append("👑 ShifAI Champion")

                if total_calories >= 100:
                    badges.append("🍎 Calorie Burner")

                for badge in badges:
                    st.success(badge)

                # ==========================
                # Monthly Fitness Challenge
                # ==========================
                st.subheader("🏆 Monthly Fitness Challenge")

                current_month = pd.Timestamp.today().strftime("%B %Y")

                monthly_df = df[df["Date"].dt.strftime("%B %Y") == current_month]

                monthly_reps = int(monthly_df["Reps"].sum())
                monthly_calories = round(monthly_df["Calories"].sum(), 2)

                challenge_target_reps = 500
                challenge_target_calories = 300

                reps_progress = min(monthly_reps / challenge_target_reps, 1.0)
                calorie_progress = min(monthly_calories / challenge_target_calories, 1.0)

                st.write(f"Challenge Month: **{current_month}**")

                ccol1, ccol2 = st.columns(2)

                with ccol1:
                    st.metric("Monthly Reps", f"{monthly_reps}/{challenge_target_reps}")
                    st.progress(reps_progress)

                with ccol2:
                    st.metric("Monthly Calories", f"{monthly_calories}/{challenge_target_calories}")
                    st.progress(calorie_progress)

                if reps_progress >= 1 and calorie_progress >= 1:
                    st.success("🥇 Gold Trophy Unlocked! Monthly challenge completed.")
                elif reps_progress >= 0.75 or calorie_progress >= 0.75:
                    st.info("🥈 Silver Progress! You are close to completing the challenge.")
                elif reps_progress >= 0.50 or calorie_progress >= 0.50:
                    st.warning("🥉 Bronze Progress! Keep going.")
                else:
                    st.info("Start your monthly challenge today.")

            # ==========================
            # Progress Analytics
            # ==========================
            elif report_option == "Progress Analytics":

                st.subheader("📈 Progress Analytics")

                exercise_chart = df.groupby("Exercise")["Reps"].sum().reset_index()

                fig1 = px.bar(
                    exercise_chart,
                    x="Exercise",
                    y="Reps",
                    title="Exercise-wise Total Reps"
                )

                st.plotly_chart(fig1, width="stretch")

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

                calorie_chart = df.groupby("Exercise")["Calories"].sum().reset_index()

                fig3 = px.pie(
                    calorie_chart,
                    names="Exercise",
                    values="Calories",
                    title="Calories Burned by Exercise"
                )

                st.plotly_chart(fig3, width="stretch")

            # ==========================
            # Achievements
            # ==========================
            elif report_option == "Achievements":

                st.subheader("🏆 Achievements")

                badges = []

                if total_workouts >= 1:
                    badges.append("🏅 First Workout")

                if total_reps >= 100:
                    badges.append("💪 100 Reps Club")

                if total_reps >= 500:
                    badges.append("🔥 500 Reps Master")

                if total_calories >= 100:
                    badges.append("🍎 Calorie Burner")

                if "Squat" in df["Exercise"].values:
                    badges.append("🏋️ Squat Warrior")

                if "Push-up" in df["Exercise"].values:
                    badges.append("💥 Push-up Master")

                if "Bicep Curl" in df["Exercise"].values:
                    badges.append("💪 Arm Builder")

                if len(badges) == 0:
                    st.info("No achievements unlocked yet.")
                else:
                    for badge in badges:
                        st.success(badge)

            # ==========================
            # Leaderboard
            # ==========================
            elif report_option == "Leaderboard":

                st.subheader("🏆 Leaderboard")

                user_files = [
                    f for f in os.listdir("users")
                    if f.endswith(".csv") and "_nutrition" not in f
                ]

                leaderboard_data = []

                for file in user_files:
                    user = file.replace(".csv", "").replace("_", " ")
                    path = os.path.join("users", file)

                    try:
                        temp_df = pd.read_csv(
                            path,
                            header=None,
                            names=["Date", "Exercise", "Reps", "Calories"]
                        )

                        temp_df["Reps"] = pd.to_numeric(temp_df["Reps"], errors="coerce").fillna(0)
                        temp_df["Calories"] = pd.to_numeric(temp_df["Calories"], errors="coerce").fillna(0)

                        leaderboard_data.append({
                            "User": user,
                            "Total Reps": int(temp_df["Reps"].sum()),
                            "Total Calories": round(temp_df["Calories"].sum(), 2),
                            "Total Workouts": len(temp_df)
                        })

                    except:
                        pass

                leaderboard_df = pd.DataFrame(leaderboard_data)

                if leaderboard_df.empty:
                    st.info("No leaderboard data found.")
                else:
                    leaderboard_df = leaderboard_df.sort_values(
                        "Total Reps",
                        ascending=False
                    ).reset_index(drop=True)

                    leaderboard_df.insert(0, "Rank", leaderboard_df.index + 1)

                    st.dataframe(leaderboard_df, width="stretch")

                    top_user = leaderboard_df.iloc[0]["User"]
                    top_reps = leaderboard_df.iloc[0]["Total Reps"]

                    st.success(f"🏆 Current Champion: {top_user} with {top_reps} reps")

            # ==========================
            # Export PDF
            # ==========================
            elif report_option == "Export PDF":

                st.subheader("📄 Export PDF Report")

                if st.button("Generate PDF Report"):
                    run_command("python -m reports.pdf_report")
                    st.success("PDF report generation started.")

            # ==========================
            # Export Excel
            # ==========================
            elif report_option == "Export Excel":

                st.subheader("📤 Export Excel Report")

                excel_file = f"{safe_name}_ShifAI_Report.xlsx"

                with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
                    df.to_excel(writer, sheet_name="Workout Data", index=False)

                    if os.path.exists(nutrition_file):
                        nutrition_df = pd.read_csv(nutrition_file)
                        nutrition_df.to_excel(writer, sheet_name="Nutrition Data", index=False)

                with open(excel_file, "rb") as file:
                    st.download_button(
                        label="Download Excel Report",
                        data=file,
                        file_name=excel_file,
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )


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
            st.error("Invalid admin credentials.")

    if st.session_state.get("admin_logged_in", False):

        import pandas as pd
        import plotly.express as px
        import os

        user_files = [
            f for f in os.listdir("users")
            if f.endswith(".csv") and "_nutrition" not in f
        ]

        summary = []

        for file in user_files:
            user = file.replace(".csv", "").replace("_", " ")
            path = os.path.join("users", file)

            try:
                df = pd.read_csv(
                    path,
                    header=None,
                    names=["Date", "Exercise", "Reps", "Calories"]
                )

                df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
                df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

                summary.append({
                    "User": user,
                    "Total Workouts": len(df),
                    "Total Reps": int(df["Reps"].sum()),
                    "Total Calories": round(df["Calories"].sum(), 2),
                    "Best Exercise": df.groupby("Exercise")["Reps"].sum().idxmax() if len(df) > 0 else "N/A"
                })

            except:
                pass

        summary_df = pd.DataFrame(summary)

        if summary_df.empty:
            st.warning("No user data found.")
        else:
            st.subheader("Users Summary")
            st.dataframe(summary_df, width="stretch")

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Users", len(summary_df))
            c2.metric("Total Reps", int(summary_df["Total Reps"].sum()))
            c3.metric("Total Calories", round(summary_df["Total Calories"].sum(), 2))

            st.subheader("Leaderboard")

            leaderboard_df = summary_df.sort_values(
                "Total Reps",
                ascending=False
            ).reset_index(drop=True)

            leaderboard_df.insert(0, "Rank", leaderboard_df.index + 1)

            st.dataframe(leaderboard_df, width="stretch")

            fig = px.bar(
                leaderboard_df,
                x="User",
                y="Total Reps",
                title="User Ranking by Reps"
            )

            st.plotly_chart(fig, width="stretch")

            selected_user = st.selectbox("View User Data", summary_df["User"].tolist())

            selected_file = selected_user.replace(" ", "_") + ".csv"
            selected_path = os.path.join("users", selected_file)

            if os.path.exists(selected_path):
                user_df = pd.read_csv(
                    selected_path,
                    header=None,
                    names=["Date", "Exercise", "Reps", "Calories"]
                )

                st.dataframe(user_df, width="stretch")
            
            st.subheader("⚙️ Admin Actions")

            action_user = st.selectbox(
                "Select User for Action",
                summary_df["User"].tolist(),
                key="admin_action_user"
            )

            action_file = action_user.replace(" ", "_") + ".csv"
            action_path = os.path.join("users", action_file)

            col_a, col_b = st.columns(2)

            with col_a:
                    confirm_reset = st.checkbox(
                        f"I confirm resetting {action_user}",
                        key="confirm_reset"
                    )

                    if st.button("Reset User Progress"):
                        if not confirm_reset:
                            st.error("Please confirm reset first.")
                        else:
                            open(action_path, "w").close()
                            st.success(f"{action_user}'s progress reset successfully.")
                            st.rerun()

            with col_b:
                confirm_delete = st.checkbox(
                    f"I confirm deleting {action_user}",
                    key="confirm_delete"
                )

                if st.button("Delete User"):
                    if not confirm_delete:
                        st.error("Please confirm deletion first.")
                    else:
                        if os.path.exists(action_path):
                            os.remove(action_path)
                            st.success(f"{action_user} deleted successfully.")
                            st.rerun()

            # ==========================
            # Export All Users Report
            # ==========================
            st.subheader("📤 Export All Users Report")

            all_users_excel = "exports/excel/ShifAI_All_Users_Report.xlsx"

            os.makedirs("exports/excel", exist_ok=True)

            if st.button("Generate All Users Excel Report"):

                with pd.ExcelWriter(all_users_excel, engine="openpyxl") as writer:
                    summary_df.to_excel(writer, sheet_name="Users Summary", index=False)
                    leaderboard_df.to_excel(writer, sheet_name="Leaderboard", index=False)

                    for file in user_files:
                        user = file.replace(".csv", "")
                        path = os.path.join("users", file)

                        try:
                            user_df = pd.read_csv(
                                path,
                                header=None,
                                names=["Date", "Exercise", "Reps", "Calories"]
                            )

                            sheet_name = user[:31]
                            user_df.to_excel(writer, sheet_name=sheet_name, index=False)

                        except:
                            pass

                st.success("All users Excel report generated successfully.")

            if os.path.exists(all_users_excel):
                with open(all_users_excel, "rb") as file:
                    st.download_button(
                        label="Download All Users Excel Report",
                        data=file,
                        file_name="ShifAI_All_Users_Report.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

# ==========================
# Workout Scheduler
# ==========================
elif category == "Workout Scheduler":

    st.subheader("📅 Workout Scheduler")

    if not user_name:
        st.error("Please login first.")

    else:
        import json
        import os
        from datetime import datetime, timedelta
        import pandas as pd

        safe_name = user_name.replace(" ", "_")
        schedule_file = f"users/{safe_name}_schedule.json"

        days = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]

        exercises = [
            "Rest",
            "Squat",
            "Push-up",
            "Bicep Curl",
            "Walking",
            "Stretching",
            "Full Body"
        ]

        st.subheader("Create Weekly Workout Schedule")

        schedule_data = {}

        for day in days:
            schedule_data[day] = st.selectbox(
                f"{day}",
                exercises,
                key=f"schedule_{day}"
            )

        if st.button("Save Weekly Schedule"):
            with open(schedule_file, "w") as file:
                json.dump(schedule_data, file, indent=4)

            st.success("Workout schedule saved successfully.")

        st.subheader("Your Saved Schedule")

        if os.path.exists(schedule_file):
            with open(schedule_file, "r") as file:
                saved_schedule = json.load(file)

            schedule_df = pd.DataFrame(
                list(saved_schedule.items()),
                columns=["Day", "Workout"]
            )

            st.dataframe(schedule_df, width="stretch")

            st.subheader("Today’s Workout")

            today_name = datetime.now().strftime("%A")
            today_workout = saved_schedule.get(today_name, "Rest")

            st.metric("Today", today_name)
            st.metric("Workout", today_workout)

            if today_workout == "Rest":
                st.info("Today is a rest day. Recovery is important.")
            else:
                st.success(f"Today's recommended workout: {today_workout}")

        else:
            st.info("No schedule saved yet.")

        # ==========================
        # Schedule Completion Tracker
        # ==========================
        completion_file = f"users/{safe_name}_schedule_completion.json"

        if os.path.exists(completion_file):
            with open(completion_file, "r") as file:
                completion_data = json.load(file)
        else:
            completion_data = {}

        today_date = datetime.now().strftime("%Y-%m-%d")

        st.subheader("✅ Today Completion")

        if today_workout == "Rest":
            st.info("Rest day does not need completion.")
        else:
            already_done = completion_data.get(today_date, False)

            if already_done:
                st.success("Today's scheduled workout is completed ✅")
            else:
                if st.button("Mark Today's Workout Completed"):
                    completion_data[today_date] = True

                    with open(completion_file, "w") as file:
                        json.dump(completion_data, file, indent=4)

                    st.success("Workout marked as completed.")
                    st.rerun()

            # ==========================
            # Weekly Schedule Progress
            # ==========================
            st.subheader("📊 Weekly Schedule Progress")

            week_start = datetime.now().date() - timedelta(days=datetime.now().weekday())

            completed_count = 0
            scheduled_count = 0

            for i in range(7):
                day_date = week_start + timedelta(days=i)
                day_name = day_date.strftime("%A")
                date_key = day_date.strftime("%Y-%m-%d")

                workout = saved_schedule.get(day_name, "Rest")

                if workout != "Rest":
                    scheduled_count += 1

                    if completion_data.get(date_key, False):
                        completed_count += 1

            if scheduled_count > 0:
                progress = completed_count / scheduled_count
            else:
                progress = 0

            pcol1, pcol2, pcol3 = st.columns(3)

            pcol1.metric("Scheduled Workouts", scheduled_count)
            pcol2.metric("Completed", completed_count)
            pcol3.metric("Progress", f"{round(progress * 100, 2)}%")

            st.progress(progress)

            if progress == 1:
                st.success("Excellent! You completed all scheduled workouts this week.")
            elif progress >= 0.5:
                st.info("Good progress. Keep going.")
            else:
                st.warning("Try to complete more scheduled workouts this week.")

# ==========================
# Project Info
# ==========================
elif category == "Project Info":

    st.subheader("About ShifAI")

    st.write("""
    **ShifAI** is an AI-powered gym fitness assistant.

    Features:
    - AI workout detection
    - Squat, push-up, and bicep curl counters
    - Voice coach
    - AI form correction
    - Face login
    - Nutrition tracking
    - Food recognition
    - Dashboard analytics
    - Admin panel
    - PDF and Excel reports
    - LLM-powered AI coach
    """)

    st.subheader("Technology Stack")

    st.write("""
    Python, Streamlit, OpenCV, YOLOv8, Pandas, Plotly, Groq AI, ReportLab
    """)