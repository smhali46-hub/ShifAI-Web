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
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand.")
        return ""

speak("ShifAI voice command system started.")

while True:
    command = listen()

    if "squat" in command:
        speak("Starting squat workout.")
        os.system("python squat_counter.py")

    elif "push" in command:
        speak("Starting push up workout.")
        os.system("python pushup_counter.py")

    elif "bicep" in command or "curl" in command:
        speak("Starting bicep curl workout.")
        os.system("python workout_counter.py")

    elif "dashboard" in command:
        speak("Opening dashboard.")
        os.system("streamlit run dashboard.py")

    elif "diet" in command:
        speak("Opening diet coach.")
        os.system("python diet_coach.py")

    elif "nutrition" in command:
        speak("Opening nutrition analyzer.")
        os.system("python nutrition_analyzer.py")

    elif "report" in command:
        speak("Generating PDF report.")
        os.system("python pdf_report.py")

    elif "exit" in command or "stop" in command:
        speak("Goodbye. Stay strong.")
        break

    else:
        speak("Please say squat, push up, bicep curl, dashboard, diet, nutrition, or report.")