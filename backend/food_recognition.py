import streamlit as st
import os
import csv
from datetime import datetime
from PIL import Image
from ultralytics import YOLO
from session_manager import get_current_user

FOOD_DATABASE = {
    "biryani": {"calories": 450, "protein": 25, "carbs": 55, "fat": 15},
    "rice": {"calories": 200, "protein": 4, "carbs": 45, "fat": 1},
    "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
    "egg": {"calories": 78, "protein": 6, "carbs": 1, "fat": 5},
    "banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0},
    "apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0},
    "milk": {"calories": 150, "protein": 8, "carbs": 12, "fat": 8},
    "oats": {"calories": 150, "protein": 5, "carbs": 27, "fat": 3},
}

model = YOLO("yolov8n-cls.pt")

user_name, user_file = get_current_user()
safe_name = user_name.replace(" ", "_")
nutrition_file = f"users/{safe_name}_nutrition.csv"

st.set_page_config(page_title="ShifAI Food Recognition", page_icon="🍔", layout="wide")

st.title("🍔 ShifAI AI Food Recognition")
st.write(f"Logged in as: **{user_name}**")

uploaded_file = st.file_uploader("Upload food image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Food Image", width="stretch")

    image_path = "temp_food.jpg"
    image.save(image_path)

    results = model(image_path)
    predicted_index = results[0].probs.top1
    predicted_name = results[0].names[predicted_index].lower()

    st.subheader("AI Prediction")
    st.write("Detected:", predicted_name)

    matched_food = None

    for food in FOOD_DATABASE:
        if food in predicted_name:
            matched_food = food
            break

    if matched_food is None:
        st.warning("Food not confidently found in ShifAI database.")
        matched_food = st.selectbox("Select food manually", list(FOOD_DATABASE.keys()))
    else:
        st.success(f"Matched food: {matched_food}")

    food = FOOD_DATABASE[matched_food]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Calories", food["calories"])
    col2.metric("Protein", f"{food['protein']} g")
    col3.metric("Carbs", f"{food['carbs']} g")
    col4.metric("Fat", f"{food['fat']} g")

    if st.button("Save Nutrition"):
        file_exists = os.path.exists(nutrition_file)

        with open(nutrition_file, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Date", "Food", "Calories", "Protein", "Carbs", "Fat"])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                matched_food,
                food["calories"],
                food["protein"],
                food["carbs"],
                food["fat"]
            ])

        st.success("Nutrition saved successfully.")

    if os.path.exists(image_path):
        os.remove(image_path)