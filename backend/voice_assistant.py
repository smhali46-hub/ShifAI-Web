import speech_recognition as sr
import pyttsx3
import os

engine = pyttsx3.init()

def speak(text):
    print("ShifAI:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand.")
        return ""

speak("Welcome to ShifAI Voice Assistant")

while True:
    command = listen()

    if "squat" in command:
        speak("Starting squat counter")
        os.system("python squat_counter.py")

    elif "push" in command:
        speak("Starting push up counter")
        os.system("python pushup_counter.py")

    elif "bicep" in command or "curl" in command:
        speak("Starting bicep curl counter")
        os.system("python workout_counter.py")

    elif "dashboard" in command:
        speak("Opening dashboard")
        os.system("streamlit run dashboard.py")

    elif "diet" in command:
        speak("Opening diet coach")
        os.system("python diet_coach.py")

    elif "progress" in command:
        speak("Showing progress report")
        os.system("python view_progress.py")

    elif "guide" in command or "training" in command:
        speak("Opening training guide")
        os.system("streamlit run training_guide.py")

    elif "plan" in command or "recommend" in command:
        speak("Opening workout recommendation engine")
        os.system("python workout_recommender.py")

    elif "exit" in command or "stop" in command:
        speak("Goodbye. Stay strong.")
        break

    else:
        speak("Please say squat, push up, bicep curl, dashboard, diet, progress, guide, or plan.")