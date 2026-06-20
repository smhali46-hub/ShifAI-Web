import streamlit as st
import os

st.set_page_config(
    page_title="ShifAI Training Guide",
    page_icon="🏋️",
    layout="wide"
)

st.title("🏋️ ShifAI Training Guide")
st.write("Learn correct exercise form before starting workout detection.")

col1, col2, col3 = st.columns(3)

with col1:
    squat_btn = st.button("🏋️ Squat")

with col2:
    pushup_btn = st.button("💪 Push-up")

with col3:
    bicep_btn = st.button("🏋️ Bicep Curl")

if squat_btn:
    exercise = "Squat"
elif pushup_btn:
    exercise = "Push-up"
elif bicep_btn:
    exercise = "Bicep Curl"
else:
    exercise = "Squat"

def show_image(path, caption):
    if os.path.exists(path):
        st.image(path, caption=caption, width="stretch")
    else:
        st.warning(f"Image not found: {path}")

if exercise == "Squat":
    st.header("✅ Correct Squat Form")
    show_image("assets/squat_guide.png", "Correct Squat Position")

    st.subheader("Steps")
    st.write("1. Stand with feet shoulder-width apart.")
    st.write("2. Keep your chest up and back straight.")
    st.write("3. Bend your knees and lower your hips.")
    st.write("4. Keep knees aligned with toes.")
    st.write("5. Push through your heels to stand up.")

    st.subheader("Common Mistakes")
    st.error("❌ Bending back too much")
    st.error("❌ Knees collapsing inward")
    st.error("❌ Not going low enough")

elif exercise == "Push-up":
    st.header("✅ Correct Push-up Form")
    show_image("assets/pushup_guide.png", "Correct Push-up Position")

    st.subheader("Steps")
    st.write("1. Keep hands slightly wider than shoulders.")
    st.write("2. Keep body straight from head to heel.")
    st.write("3. Lower chest close to floor.")
    st.write("4. Push back up with control.")

    st.subheader("Common Mistakes")
    st.error("❌ Hips dropping down")
    st.error("❌ Elbows flaring too wide")
    st.error("❌ Half repetitions")

elif exercise == "Bicep Curl":
    st.header("✅ Correct Bicep Curl Form")
    show_image("assets/bicep_guide.png", "Correct Bicep Curl Position")

    st.subheader("Steps")
    st.write("1. Stand straight.")
    st.write("2. Keep elbows close to your body.")
    st.write("3. Curl slowly upward.")
    st.write("4. Lower the weight with control.")

    st.subheader("Common Mistakes")
    st.error("❌ Swinging the body")
    st.error("❌ Moving elbows forward")
    st.error("❌ Dropping weight too fast")