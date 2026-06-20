import pyttsx3
import time

engine = pyttsx3.init()
last_spoken_time = 0

def speak(message):
    global last_spoken_time

    current_time = time.time()

    if current_time - last_spoken_time >= 3:
        print("ShifAI Voice:", message)
        engine.say(message)
        engine.runAndWait()
        last_spoken_time = current_time