import pandas as pd
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from auth.session_manager import get_current_user

user_name, user_file = get_current_user()

if not os.path.exists(user_file):
    print("No workout data found.")
    exit()

try:
    df = pd.read_csv(
        user_file,
        header=None,
        names=["Date", "Exercise", "Reps", "Calories"]
    )
except pd.errors.EmptyDataError:
    print("Workout file is empty. Please complete one workout first.")
    exit()

df["Reps"] = pd.to_numeric(df["Reps"], errors="coerce").fillna(0)
df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce").fillna(0)

total_workouts = len(df)
total_reps = int(df["Reps"].sum())
total_calories = round(df["Calories"].sum(), 2)

if total_workouts > 0:
    best_exercise = df.groupby("Exercise")["Reps"].sum().idxmax()
else:
    best_exercise = "N/A"

pdf_name = f"{user_name.replace(' ', '_')}_ShifAI_Report.pdf"

c = canvas.Canvas(pdf_name, pagesize=A4)
width, height = A4

c.setFont("Helvetica-Bold", 22)
c.drawString(50, height - 60, "ShifAI Fitness Report")

c.setFont("Helvetica", 12)
c.drawString(50, height - 100, f"User Name: {user_name}")
c.drawString(50, height - 125, f"Total Workouts: {total_workouts}")
c.drawString(50, height - 150, f"Total Reps: {total_reps}")
c.drawString(50, height - 175, f"Total Calories: {total_calories}")
c.drawString(50, height - 200, f"Best Exercise: {best_exercise}")

c.setFont("Helvetica-Bold", 14)
c.drawString(50, height - 250, "Workout History")

y = height - 280
c.setFont("Helvetica", 10)

for index, row in df.iterrows():
    line = f"{row['Date']} | {row['Exercise']} | Reps: {int(row['Reps'])} | Calories: {row['Calories']}"
    c.drawString(50, y, line)
    y -= 20

    if y < 50:
        c.showPage()
        y = height - 50
        c.setFont("Helvetica", 10)

c.save()

print(f"PDF Report created successfully: {pdf_name}")