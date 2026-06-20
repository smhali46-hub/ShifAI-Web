import streamlit as st
import pandas as pd
import os
import plotly.express as px
from dotenv import load_dotenv

load_dotenv()

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "ShifAI@2026")

st.set_page_config(
    page_title="ShifAI Admin Panel",
    page_icon="🛠️",
    layout="wide"
)

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

st.title("🛠️ ShifAI Admin Panel")

if not st.session_state.admin_logged_in:
    st.subheader("Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            st.session_state.admin_logged_in = True
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid username or password")

    st.stop()

st.sidebar.success("Admin Logged In")

if st.sidebar.button("Logout"):
    st.session_state.admin_logged_in = False
    st.rerun()

st.write("Monitor all registered users and their workout performance.")

USERS_FOLDER = "users"

if not os.path.exists(USERS_FOLDER):
    st.warning("No users folder found.")
else:
    user_files = [
    f for f in os.listdir(USERS_FOLDER)
    if f.endswith(".csv") and "_nutrition" not in f
    ]

    if len(user_files) == 0:
        st.warning("No registered users found.")
    else:
        summary_data = []

        for file in user_files:
            user_name = file.replace(".csv", "").replace("_", " ")
            file_path = os.path.join(USERS_FOLDER, file)

            try:
                df = pd.read_csv(
                file_path,
                header=None,
                names=["Date", "Exercise", "Reps", "Calories"]
                )

                df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
                df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

                total_workouts = len(df)
                total_reps = int(df["Reps"].sum())
                total_calories = round(df["Calories"].sum(), 2)

                if total_workouts > 0:
                    best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
                else:
                    best_exercise = "N/A"

                summary_data.append({
                    "User": user_name,
                    "Total Workouts": total_workouts,
                    "Total Reps": total_reps,
                    "Total Calories": total_calories,
                    "Best Exercise": best_exercise
                })

            except:
                summary_data.append({
                    "User": user_name,
                    "Total Workouts": 0,
                    "Total Reps": 0,
                    "Total Calories": 0,
                    "Best Exercise": "No Data"
                })

        summary_df = pd.DataFrame(summary_data)

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Users", len(summary_df))
        col2.metric("Total Reps All Users", int(summary_df["Total Reps"].sum()))
        col3.metric(
            "Best Performer",
            summary_df.sort_values("Total Reps", ascending=False).iloc[0]["User"]
        )

        st.subheader("Registered Users Summary")
        st.dataframe(summary_df, width="stretch")

        st.subheader("User-wise Total Reps")
        fig1 = px.bar(summary_df, x="User", y="Total Reps", title="Total Reps by User")
        st.plotly_chart(fig1, width="stretch")

        st.subheader("User-wise Calories")
        fig2 = px.bar(summary_df, x="User", y="Total Calories", title="Calories Burned by User")
        st.plotly_chart(fig2, width="stretch")

        st.subheader("View Individual User Data")
        selected_user = st.selectbox("Select User", summary_df["User"].tolist())

        selected_file = selected_user.replace(" ", "_") + ".csv"
        selected_path = os.path.join(USERS_FOLDER, selected_file)

        if os.path.exists(selected_path):
            user_df = pd.read_csv(selected_path)
            st.dataframe(user_df, width="stretch")


    # ==========================
# Leaderboard
# ==========================
st.subheader("🏆 ShifAI Leaderboard")

leaderboard_df = summary_df.sort_values(
    by=["Total Reps", "Total Calories"],
    ascending=False
).reset_index(drop=True)

leaderboard_df.insert(0, "Rank", leaderboard_df.index + 1)

st.dataframe(leaderboard_df, width="stretch")

top_user = leaderboard_df.iloc[0]["User"]
top_reps = leaderboard_df.iloc[0]["Total Reps"]

st.success(f"🏆 Current Champion: {top_user} with {top_reps} reps")




fig_leaderboard = px.bar(
    leaderboard_df,
    x="User",
    y="Total Reps",
    title="User Ranking by Total Reps",
    text="Rank"
)

st.plotly_chart(fig_leaderboard, width="stretch")